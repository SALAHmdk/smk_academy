package com.smktech.livareo.data.db

import com.google.common.truth.Truth.assertThat
import org.junit.Test
import java.io.File

/**
 * Garde-fous de mise à jour : une nouvelle version de l'application doit s'installer par-dessus
 * l'ancienne SANS effacer les tournées. Room efface la base si le schéma change sans migration
 * lorsque la migration destructive est activée ; elle plante sinon. Ces tests l'interdisent.
 */
class UpgradeSafetyTest {
    // @Database n'est pas conservée à l'exécution : la version est lue dans la déclaration de la base.
    private val version = Regex("@Database\\([^)]*?version\\s*=\\s*(\\d+)", RegexOption.DOT_MATCHES_ALL)
        .find(File("src/main/java/com/smktech/livareo/data/db/Daos.kt").readText())!!.groupValues[1].toInt()
    private val schemaDir = File("schemas/com.smktech.livareo.data.db.LivareoDatabase")

    @Test fun everySchemaVersionIsExported() {
        // Chaque version publiée doit avoir son schéma versionné, base des tests de migration.
        (1..version).forEach { assertThat(File(schemaDir, "$it.json").exists()).isTrue() }
    }

    @Test fun neverDestroysUserDataOnUpgrade() {
        val sources = File("src/main/java").walkTopDown().filter { it.extension == "kt" }.map { it.readText() }.joinToString("\n")
        assertThat(sources).doesNotContain("fallbackToDestructiveMigration")
        if (version > 1) {
            // Toute montée de version de la base doit fournir ses migrations explicites.
            assertThat(sources).contains("addMigrations(")
        }
    }
}
