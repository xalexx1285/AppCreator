package com.ideaforgeai.data

class IdeaForgeRepository(private val api: IdeaForgeApi = ApiClient.create()) {
    private var token: String? = null
    private val authHeader: String get() = "Bearer ${token.orEmpty()}"

    suspend fun register(email: String, password: String, name: String): UserDto {
        val response = api.register(AuthRequest(email = email, password = password, name = name))
        token = response.accessToken
        return response.user
    }

    suspend fun login(email: String, password: String): UserDto {
        val response = api.login(AuthRequest(email = email, password = password))
        token = response.accessToken
        return response.user
    }

    suspend fun startIdeaRun(): IdeaRunDto = api.startIdeaRun(authHeader)
    suspend fun selectIdea(id: String): IdeaDto = api.updateIdea(authHeader, id, IdeaUpdateRequest(status = "selected", isFavorite = true))
    suspend fun createBrief(id: String): ProductBriefDto = api.productBrief(authHeader, id)
    suspend fun createLandingPage(id: String): LandingPageDto = api.landingPage(authHeader, id)
    suspend fun publish(id: String): LandingPageDto = api.publish(authHeader, id)
    suspend fun metrics(id: String): MetricsDto = api.metrics(authHeader, id)
    suspend fun report(id: String): ValidationReportDto = api.validationReport(authHeader, id)
}
