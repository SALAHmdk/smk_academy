package com.smktech.livareo.di

import com.smktech.livareo.data.repo.TourRepository
import dagger.hilt.EntryPoint
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent

/** Accès au dépôt hors des écrans (tests d'interface, futurs widgets ou raccourcis). */
@EntryPoint
@InstallIn(SingletonComponent::class)
interface RepositoryEntryPoint {
    fun tourRepository(): TourRepository
}
