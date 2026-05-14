package com.ideaforgeai.data

import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.Header
import retrofit2.http.PATCH
import retrofit2.http.POST
import retrofit2.http.Path

interface IdeaForgeApi {
    @POST("auth/register")
    suspend fun register(@Body request: AuthRequest): AuthResponse

    @POST("auth/login")
    suspend fun login(@Body request: AuthRequest): AuthResponse

    @GET("me")
    suspend fun me(@Header("Authorization") auth: String): Map<String, kotlinx.serialization.json.JsonElement>

    @POST("idea-runs")
    suspend fun startIdeaRun(@Header("Authorization") auth: String, @Body body: Map<String, String> = emptyMap()): IdeaRunDto

    @PATCH("ideas/{id}")
    suspend fun updateIdea(@Header("Authorization") auth: String, @Path("id") id: String, @Body request: IdeaUpdateRequest): IdeaDto

    @POST("ideas/{id}/product-brief")
    suspend fun productBrief(@Header("Authorization") auth: String, @Path("id") id: String): ProductBriefDto

    @POST("ideas/{id}/landing-page")
    suspend fun landingPage(@Header("Authorization") auth: String, @Path("id") id: String): LandingPageDto

    @POST("landing-pages/{id}/publish")
    suspend fun publish(@Header("Authorization") auth: String, @Path("id") id: String): LandingPageDto

    @GET("landing-pages/{id}/metrics")
    suspend fun metrics(@Header("Authorization") auth: String, @Path("id") id: String): MetricsDto

    @POST("landing-pages/{id}/validation-report")
    suspend fun validationReport(@Header("Authorization") auth: String, @Path("id") id: String): ValidationReportDto
}
