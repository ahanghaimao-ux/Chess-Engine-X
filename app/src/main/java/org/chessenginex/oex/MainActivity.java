package org.chessenginex.oex;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;

public final class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        TextView message = new TextView(this);
        message.setText("Chess Engine X\n\nOEX engine package for Chessis.\nSelect Chess Engine X in Chessis engine settings.");
        message.setTextSize(18);
        message.setPadding(32, 48, 32, 32);
        setContentView(message);
    }
}
