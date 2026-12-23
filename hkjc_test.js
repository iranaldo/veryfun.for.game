const { FootballAPI } = require('hkjc-api');
(async () => {
  const api = new FootballAPI();
  try {
    const matches = await api.getAllFootballMatches({ oddsTypes: ['HAD', 'CHL'] });
    console.log('matches:', matches.length);
    for (const m of matches.slice(0, 5)) {
      console.log(JSON.stringify(m).slice(0, 400));
    }
    const live = matches.find(m => JSON.stringify(m).toLowerCase().includes('running'));
    if (live) {
      const r = await api.getRunningMatch(live.id);
      console.log('running:', JSON.stringify(r).slice(0, 1500));
      console.log('corner in running:', JSON.stringify(r).toLowerCase().includes('corner'));
    } else {
      console.log('no live match found in list');
    }
  } catch (e) {
    console.log('ERROR:', e.message);
  }
})();
