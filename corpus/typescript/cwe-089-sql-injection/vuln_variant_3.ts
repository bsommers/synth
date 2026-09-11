import { Knex } from "knex";

export async function searchArticles(knex: Knex, term: string): Promise<any> {
    // GOLD: CWE-089
    return await knex.raw(`SELECT * FROM articles WHERE title LIKE "%${term}%"`);
}
