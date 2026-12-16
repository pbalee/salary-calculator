// Biztonságos híd a felület és a fájlrendszer között (mentés / megnyitás ablak)
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('desktopFile', {
  save: (name, text) => ipcRenderer.invoke('file-save', name, text),
  open: () => ipcRenderer.invoke('file-open'),
  printPdf: (name, landscape) => ipcRenderer.invoke('print-pdf', name, !!landscape)
});
