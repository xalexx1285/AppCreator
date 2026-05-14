package com.ideaforgeai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.ideaforgeai.data.IdeaDto
import com.ideaforgeai.data.IdeaForgeRepository
import com.ideaforgeai.data.LandingPageDto
import com.ideaforgeai.data.ProductBriefDto
import com.ideaforgeai.data.ValidationReportDto
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { IdeaForgeApp() }
    }
}

@Composable
fun IdeaForgeApp(repository: IdeaForgeRepository = remember { IdeaForgeRepository() }) {
    val scope = rememberCoroutineScope()
    var email by remember { mutableStateOf("max@example.com") }
    var password by remember { mutableStateOf("secret-password") }
    var status by remember { mutableStateOf("Bereit") }
    var ideas by remember { mutableStateOf<List<IdeaDto>>(emptyList()) }
    var selectedIdea by remember { mutableStateOf<IdeaDto?>(null) }
    var brief by remember { mutableStateOf<ProductBriefDto?>(null) }
    var landingPage by remember { mutableStateOf<LandingPageDto?>(null) }
    var report by remember { mutableStateOf<ValidationReportDto?>(null) }

    MaterialTheme {
        Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Text("IdeaForge AI", style = MaterialTheme.typography.headlineMedium)
            Text(status)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedTextField(email, { email = it }, label = { Text("Email") }, modifier = Modifier.weight(1f))
                OutlinedTextField(password, { password = it }, label = { Text("Passwort") }, modifier = Modifier.weight(1f))
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button(onClick = { scope.launch { runCatching { repository.register(email, password, "Max") }.onSuccess { status = "Registriert: ${it.email}" }.onFailure { status = it.message ?: "Fehler" } } }) { Text("Registrieren") }
                Button(onClick = { scope.launch { runCatching { repository.login(email, password) }.onSuccess { status = "Login: ${it.email}" }.onFailure { status = it.message ?: "Fehler" } } }) { Text("Login") }
                Button(onClick = { scope.launch { runCatching { repository.startIdeaRun() }.onSuccess { ideas = it.ideas; status = "${it.ideas.size} Ideen generiert" }.onFailure { status = it.message ?: "Fehler" } } }) { Text("Ideen generieren") }
            }
            LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.weight(1f)) {
                items(ideas) { idea ->
                    Card(Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                            Text("${idea.title} · Score ${idea.totalScore}", style = MaterialTheme.typography.titleMedium)
                            Text(idea.problem)
                            Button(onClick = { scope.launch { selectedIdea = repository.selectIdea(idea.id); brief = repository.createBrief(idea.id); landingPage = repository.createLandingPage(idea.id); status = "Brief und Landingpage erstellt" } }) { Text("Auswählen + Brief + Landingpage") }
                        }
                    }
                }
            }
            brief?.let { Text("Brief: ${it.oneLiner}") }
            landingPage?.let { page ->
                Text("Landingpage: /l/${page.slug}")
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(onClick = { scope.launch { landingPage = repository.publish(page.id); status = "Veröffentlicht" } }) { Text("Publizieren") }
                    Button(onClick = { scope.launch { report = repository.report(page.id); status = "Report erstellt" } }) { Text("Report") }
                }
            }
            report?.let { Text("Signal: ${it.signal} · ${it.recommendation}") }
        }
    }
}
