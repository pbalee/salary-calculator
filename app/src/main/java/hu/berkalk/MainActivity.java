package hu.berkalk;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

public class MainActivity extends Activity {
    private static final int REQ_SAVE = 101, REQ_OPEN = 102;
    private WebView web;
    private String pendingText;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(0xFF07040F);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setTextZoom(100);
        web.setWebViewClient(new WebViewClient());
        web.addJavascriptInterface(new Bar(), "AndroidBar");
        web.addJavascriptInterface(new FileBridge(), "AndroidFile");
        setContentView(web);
        if (state != null) web.restoreState(state);
        else web.loadUrl("file:///android_asset/index.html");
    }

    /** A téma színéhez igazítja az állapot- és navigációs sávot. */
    class Bar {
        @JavascriptInterface
        public void bar(final String color, final boolean light) {
            runOnUiThread(() -> {
                try {
                    int c = Color.parseColor(color);
                    getWindow().setStatusBarColor(c);
                    getWindow().setNavigationBarColor(c);
                    web.setBackgroundColor(c);
                    View d = getWindow().getDecorView();
                    int f = d.getSystemUiVisibility();
                    int bits = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
                    d.setSystemUiVisibility(light ? (f | bits) : (f & ~bits));
                } catch (Exception ignored) { }
            });
        }
    }

    /** Adatfájl mentése / megnyitása a rendszer fájlválasztójával. */
    class FileBridge {
        @JavascriptInterface
        public void save(final String name, final String text) {
            runOnUiThread(() -> {
                pendingText = text;
                Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("application/json");
                i.putExtra(Intent.EXTRA_TITLE, name);
                try { startActivityForResult(i, REQ_SAVE); } catch (Exception e) { js("window.__fileSaved(false)"); }
            });
        }

        @JavascriptInterface
        public void print(final String name) { print(name, false); }

        @JavascriptInterface
        public void print(final String name, final boolean landscape) {
            runOnUiThread(() -> {
                try {
                    PrintManager pm = (PrintManager) getSystemService(PRINT_SERVICE);
                    PrintAttributes attrs = new PrintAttributes.Builder()
                        .setMediaSize(landscape ? PrintAttributes.MediaSize.ISO_A4.asLandscape() : PrintAttributes.MediaSize.ISO_A4.asPortrait())
                        .setMinMargins(PrintAttributes.Margins.NO_MARGINS)
                        .build();
                    pm.print(name, web.createPrintDocumentAdapter(name), attrs);
                } catch (Exception e) { js("window.__printDone(false)"); }
            });
        }

        @JavascriptInterface
        public void open() {
            runOnUiThread(() -> {
                Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("*/*");
                try { startActivityForResult(i, REQ_OPEN); } catch (Exception e) { js("window.__fileOpened(null)"); }
            });
        }
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        Uri uri = (res == RESULT_OK && data != null) ? data.getData() : null;
        if (req == REQ_SAVE) {
            boolean ok = false;
            if (uri != null && pendingText != null) {
                try (OutputStream os = getContentResolver().openOutputStream(uri, "wt")) {
                    os.write(pendingText.getBytes(StandardCharsets.UTF_8));
                    ok = true;
                } catch (Exception ignored) { }
            }
            pendingText = null;
            js("window.__fileSaved(" + ok + ")");
        } else if (req == REQ_OPEN) {
            if (uri == null) { js("window.__fileOpened(null)"); return; }
            try (InputStream is = getContentResolver().openInputStream(uri)) {
                ByteArrayOutputStream bo = new ByteArrayOutputStream();
                byte[] buf = new byte[8192]; int n;
                while ((n = is.read(buf)) > 0) bo.write(buf, 0, n);
                String text = new String(bo.toByteArray(), StandardCharsets.UTF_8);
                js("window.__fileOpened(" + JSONObject.quote(text) + ")");
            } catch (Exception e) { js("window.__fileOpened(null)"); }
        }
    }

    private void js(String code) { web.post(() -> web.evaluateJavascript(code, null)); }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    public void onBackPressed() {
        // Nyitott ablak vagy nem a Hónap fül: azt zárja be, különben kilép
        web.evaluateJavascript(
            "(function(){var i=document.getElementById('imp');if(i&&!i.hidden){i.hidden=true;return 1}" +
            "var s=document.getElementById('shade');" +
            "if(s&&!s.hidden){s.hidden=true;return 1}" +
            "var m=document.getElementById('v-month');" +
            "if(m&&m.hidden){document.querySelector('.tabs button[data-tab=month]').click();return 1}" +
            "return 0})()",
            v -> { if (!"1".equals(v)) finish(); });
    }
}
