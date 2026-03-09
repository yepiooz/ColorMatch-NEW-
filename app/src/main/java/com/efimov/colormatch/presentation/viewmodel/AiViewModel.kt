package com.efimov.colormatch.presentation.viewmodel

import androidx.compose.ui.graphics.Color
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.efimov.colormatch.domain.model.AiResponse
import com.efimov.colormatch.domain.usercase.AskAiUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

/**
 * ViewModel для AI-ассистента по цветам
 */
@HiltViewModel
class AiViewModel @Inject constructor(
    private val askAiUseCase: AskAiUseCase
) : ViewModel() {

    private val _response = MutableStateFlow<AiResponse>(AiResponse.Idle)
    val response: StateFlow<AiResponse> = _response

    private val _inputText = MutableStateFlow("")
    val inputText: StateFlow<String> = _inputText

    private val _chatHistory = MutableStateFlow<List<ChatMessage>>(emptyList())
    val chatHistory: StateFlow<List<ChatMessage>> = _chatHistory

    /**
     * Установить текст ввода
     */
    fun setInputText(text: String) {
        _inputText.value = text
    }

    /**
     * Отправить сообщение AI-ассистенту
     */
    fun sendMessage(message: String, currentColor: Color? = null) {
        if (message.isBlank()) return

        // Добавляем сообщение пользователя в историю
        val userMessage = ChatMessage(
            text = message,
            isUser = true,
            color = currentColor
        )
        _chatHistory.value = _chatHistory.value + userMessage
        _inputText.value = ""
        _response.value = AiResponse.Loading

        viewModelScope.launch {
            // Формируем промпт с контекстом цвета
            val prompt = buildPrompt(message, currentColor)
            val result = askAiUseCase(prompt)
            _response.value = result

            // Добавляем ответ AI в историю
            if (result is AiResponse.Success) {
                val aiMessage = ChatMessage(
                    text = result.text,
                    isUser = false,
                    color = null
                )
                _chatHistory.value = _chatHistory.value + aiMessage
            }
        }
    }

    /**
     * Очистить историю чата
     */
    fun clearHistory() {
        _chatHistory.value = emptyList()
        _response.value = AiResponse.Idle
    }

    /**
     * Построить промпт с контекстом цвета
     */
    private fun buildPrompt(message: String, currentColor: Color?): String {
        return if (currentColor != null) {
            val hsv = FloatArray(3)
            android.graphics.Color.RGBToHSV(
                (currentColor.red * 255).toInt(),
                (currentColor.green * 255).toInt(),
                (currentColor.blue * 255).toInt(),
                hsv
            )
            val colorContext = """
Текущий цвет пользователя: RGB(${(currentColor.red * 255).toInt()}, ${(currentColor.green * 255).toInt()}, ${(currentColor.blue * 255).toInt()}), 
HSV: H=${hsv[0].toInt()}°, S=${(hsv[1] * 100).toInt()}%, V=${(hsv[2] * 100).toInt()}%
"""
            colorContext + "\n" + message
        } else {
            message
        }
    }
}

/**
 * Сообщение в чате
 */
data class ChatMessage(
    val text: String,
    val isUser: Boolean,
    val color: Color?
)