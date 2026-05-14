package com.ideaforgeai.data

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
data class AuthRequest(val email: String, val password: String, val name: String? = null)

@Serializable
data class AuthResponse(
    @SerialName("access_token") val accessToken: String,
    @SerialName("token_type") val tokenType: String,
    val user: UserDto,
)

@Serializable
data class UserDto(val id: String, val email: String, val name: String? = null)

@Serializable
data class ProfileRequest(
    val interests: List<String>,
    val skills: List<String>,
    @SerialName("target_goal") val targetGoal: String,
    @SerialName("market_preference") val marketPreference: String = "any",
    @SerialName("complexity_preference") val complexityPreference: String = "medium",
    @SerialName("monetization_preference") val monetizationPreference: String = "unknown",
    @SerialName("excluded_markets") val excludedMarkets: List<String> = emptyList(),
    @SerialName("preferred_language") val preferredLanguage: String = "de",
)

@Serializable
data class IdeaRunDto(val id: String, val status: String, val ideas: List<IdeaDto>)

@Serializable
data class IdeaDto(
    val id: String,
    val title: String,
    val problem: String,
    val solution: String,
    @SerialName("target_audience") val targetAudience: String,
    @SerialName("total_score") val totalScore: Int,
    val status: String,
    @SerialName("is_favorite") val isFavorite: Boolean,
)

@Serializable
data class IdeaUpdateRequest(val status: String? = null, @SerialName("is_favorite") val isFavorite: Boolean? = null)

@Serializable
data class ProductBriefDto(
    val id: String,
    val name: String,
    @SerialName("one_liner") val oneLiner: String,
    @SerialName("mvp_features") val mvpFeatures: List<String>,
    val monetization: String,
)

@Serializable
data class LandingPageDto(
    val id: String,
    val slug: String,
    val headline: String,
    val subheadline: String,
    @SerialName("cta_text") val ctaText: String,
    @SerialName("is_published") val isPublished: Boolean,
)

@Serializable
data class MetricsDto(val pageviews: Int, val signups: Int, @SerialName("conversion_rate") val conversionRate: Double)

@Serializable
data class ValidationReportDto(val signal: String, val confidence: Double, val recommendation: String)
