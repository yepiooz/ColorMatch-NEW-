package com.efimov.colormatch.domain.repository

import com.efimov.colormatch.domain.model.AiResponse

/**
 * Интерфейс репозитория для AI
 */
interface AiRepository {
    /**
     * Отправить вопрос AI-ассистенту
     * @param message вопрос пользователя
     * @return ответ AI или ошибка
     */
    suspend fun askQuestion(message: String): AiResponse
}