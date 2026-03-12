package com.example.bazimatcher

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.IOException

class MainActivity : AppCompatActivity() {
    private val client = OkHttpClient()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val baseUrl = findViewById<EditText>(R.id.baseUrl)
        val videoUrl = findViewById<EditText>(R.id.videoUrl)
        val targetBazi = findViewById<EditText>(R.id.targetBazi)
        val result = findViewById<TextView>(R.id.result)
        val searchBtn = findViewById<Button>(R.id.searchBtn)

        searchBtn.setOnClickListener {
            val base = baseUrl.text.toString().trim().removeSuffix("/")
            val video = videoUrl.text.toString().trim()
            val bazi = targetBazi.text.toString().trim()

            if (base.isEmpty() || video.isEmpty() || bazi.isEmpty()) {
                result.text = "请填写服务地址、视频链接和目标八字"
                return@setOnClickListener
            }

            val json = """
                {"video_url":"$video","target_bazi":"$bazi","max_pages":3}
            """.trimIndent()

            val req = Request.Builder()
                .url("$base/match")
                .post(json.toRequestBody("application/json".toMediaType()))
                .build()

            Thread {
                try {
                    client.newCall(req).execute().use { resp ->
                        val body = resp.body?.string() ?: ""
                        runOnUiThread {
                            result.text = if (resp.isSuccessful) body else "请求失败(${resp.code}): $body"
                        }
                    }
                } catch (e: IOException) {
                    runOnUiThread { result.text = "网络异常: ${e.message}" }
                }
            }.start()
        }
    }
}
