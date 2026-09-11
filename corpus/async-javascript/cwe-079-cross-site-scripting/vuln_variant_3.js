async function renderDashboard(res, userPromise, statsPromise) {
    const [user, stats] = await Promise.all([userPromise, statsPromise]);
    const markup = `<h1>User: ${user.name}</h1><p>Visits: ${stats.count}</p>`;
    // GOLD: CWE-079
    res.send(markup);
}

module.exports = { renderDashboard };
