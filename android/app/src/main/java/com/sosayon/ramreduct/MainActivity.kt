package com.sosayon.ramreduct

import android.app.ActivityManager
import android.os.Bundle
import android.widget.TextView

class MainActivity : android.app.Activity() {
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val view = TextView(this).apply { textSize = 20f; setPadding(32, 48, 32, 32) }
        setContentView(view)
        val manager = getSystemService(ACTIVITY_SERVICE) as ActivityManager
        val info = ActivityManager.MemoryInfo()
        manager.getMemoryInfo(info)
        val total = info.totalMem / 1024 / 1024
        val available = info.availMem / 1024 / 1024
        val used = 100 - (available * 100 / total)
        view.text = "RAM Reduct\\n\\nRAM usada: $used%\\nDisponible: ${available} MB\\nTotal: ${total} MB\\n\\nEstado: " +
            if (info.lowMemory) "ALERTA" else "normal"
    }
}
