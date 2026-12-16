// Bérkalkulátor – asztali változat (Windows / Linux)
const { app, BrowserWindow, shell, Menu, ipcMain, dialog, screen } = require('electron');
const path = require('path');
const fs = require('fs');

let win;
const FILTERS = [{ name: 'Bérkalkulátor adatfájl', extensions: ['json'] }, { name: 'Minden fájl', extensions: ['*'] }];

function createWindow() {
  const wa = screen.getPrimaryDisplay().workAreaSize;
  win = new BrowserWindow({
    width: Math.min(1280, wa.width - 40),
    height: Math.min(860, wa.height - 40),
    minWidth: 380,
    minHeight: 600,
    backgroundColor: '#07040f',
    title: 'Bérkalkulátor',
    icon: path.join(__dirname, 'build', 'icon.png'),
    autoHideMenuBar: true,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      spellcheck: false
    }
  });
  Menu.setApplicationMenu(null);
  win.loadFile(path.join(__dirname, 'web', 'index.html'));
  win.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('file://')) { e.preventDefault(); shell.openExternal(url); } });
}

ipcMain.handle('file-save', async (_e, name, text) => {
  const r = await dialog.showSaveDialog(win, { title: 'Adatok mentése', defaultPath: path.join(app.getPath('documents'), name), filters: FILTERS });
  if (r.canceled || !r.filePath) return false;
  fs.writeFileSync(r.filePath, text, 'utf8');
  return true;
});

ipcMain.handle('file-open', async () => {
  const r = await dialog.showOpenDialog(win, { title: 'Adatfájl megnyitása', defaultPath: app.getPath('documents'), properties: ['openFile'], filters: FILTERS });
  if (r.canceled || !r.filePaths.length) return null;
  return fs.readFileSync(r.filePaths[0], 'utf8');
});

ipcMain.handle('print-pdf', async (_e, name, landscape) => {
  const data = await win.webContents.printToPDF({ printBackground: true, pageSize: 'A4', landscape: !!landscape, preferCSSPageSize: true, margins: { marginType: 'none' } });
  const r = await dialog.showSaveDialog(win, { title: 'PDF mentése', defaultPath: path.join(app.getPath('documents'), name), filters: [{ name: 'PDF', extensions: ['pdf'] }] });
  if (r.canceled || !r.filePath) return false;
  fs.writeFileSync(r.filePath, data);
  return true;
});

app.whenReady().then(() => {
  createWindow();
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createWindow(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
