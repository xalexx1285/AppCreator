package com.ideaforgeai.data

import com.ideaforgeai.BuildConfig
import com.jakewharton.retrofit2.converter.kotlinx.serialization.asConverterFactory
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import retrofit2.Retrofit

object ApiClient {
    private val json = Json { ignoreUnknownKeys = true }

    fun create(baseUrl: String = BuildConfig.IDEAFORGE_API_BASE_URL): IdeaForgeApi {
        return Retrofit.Builder()
            .baseUrl(baseUrl)
            .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
            .build()
            .create(IdeaForgeApi::class.java)
    }
}
