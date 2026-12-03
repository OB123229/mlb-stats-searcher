let currentPlayerId = null;
let currentPlayerName = "";
console.log("js file is running");

const statLabels = {
    homeRuns: "Home Runs",
    avg: "Batting Average",
    runs: "Runs",
    hits: "Hits",
    doubles: "Doubles",
    triples: "Triples",
    rbi: "Runs Batted In",
    baseOnBalls: "Walks (BB)",
    strikeOuts: "Strikeouts",
    stolenBases: "Stolen Bases",
    obp: "On-Base % (OBP)",
    slg: "Slugging % (SLG)",
    ops: "OPS",
    gamesPlayed: "Games Played",
    atBats: "At Bats",
    totalBases: "Total Bases",
    plateAppearances: "Plate Appearances",
    caughtStealing: "Caught Stealing",
    hitByPitch: "Hit By Pitch",
    sacBunts: "Sac Bunts",
    sacFlies: "Sac Flies",
    groundIntoDoublePlay: "Ground Into Double Play",
    intentionalWalks: "Intentional Walks",
    leftOnBase: "Left On Base"
  };
  const pitchingStatLabels = {
    wins: "Wins",
    losses: "Losses",
    era: "ERA",
    gamesPlayed: "Games Played",
    gamesStarted: "Games Started",
    completeGames: "Complete Games",
    shutouts: "Shutouts",
    saves: "Saves",
    inningsPitched: "Innings Pitched",
    hits: "Hits Allowed",
    runs: "Runs Allowed",
    earnedRuns: "Earned Runs",
    homeRuns: "Home Runs Allowed",
    baseOnBalls: "Walks (BB)",
    strikeOuts: "Strikeouts",
    whip: "WHIP",
    battingAverage: "Opponent Batting Avg",
    pitchesThrown: "Pitches Thrown",
    strikes: "Strikes",
    hitBatsmen: "Hit Batsmen",
    balks: "Balks",
    wildPitches: "Wild Pitches",
    intentionalWalks: "Intentional Walks",
    pickoffs: "Pickoffs"
  };

let allSelected = false;

function toggle_all() {
  const checkboxes = document.querySelectorAll('input[name="stat"]');
  allSelected = !allSelected;

  checkboxes.forEach(cb => cb.checked = allSelected);

  // change button text
  const btn = document.getElementById("toggleAllBtn");
  btn.innerText = allSelected ? "Deselect All" : "Select All";
}


//search player function
async function searchPlayer() {
  const name = document.getElementById("playerName").value;
  const res = await fetch(`/player-id?name=${encodeURIComponent(name)}`);
  const data = await res.json();

  const resultsDiv = document.getElementById("results"); 
  resultsDiv.innerHTML = ""; 

  if (data.playerId) {
    currentPlayerId = data.playerId;
    currentPlayerName = data.fullName;
    console.log("Search triggered");

    // player found message
    const message = document.createElement("div");
    message.innerText = `Player Found: ${data.fullName}`;

    // profile image
    const headshot = document.createElement("img");
    headshot.src = `https://midfield.mlbstatic.com/v1/people/${currentPlayerId}/spots/240`;
    headshot.alt = currentPlayerName;

    // style elements in js to make sure i could see generated image
    headshot.width = 100;
    headshot.height = 100;
    headshot.style.borderRadius = "50%";
    headshot.style.marginTop = "10px";
    headshot.style.display = "block";

    // append results to div
    resultsDiv.appendChild(message);
    resultsDiv.appendChild(headshot);
    console.log("Headshot added:", headshot.src);
  }
    
  // if player cant be found
   else {
    currentPlayerId = null;
    currentPlayerName = "";
    document.getElementById("results").innerText = "Player not found.";
  }
}

// function to get the stats
async function fetchStats() {
    if (!currentPlayerId) {
      alert("Search for a player first.");
      return;
    }
  
    const selectedStats = Array.from(document.querySelectorAll('input[name="stat"]:checked'))
      .map(cb => cb.value)
      .join(',');
  
    const season = document.getElementById("season").value;
    const playerName = currentPlayerName;
  
    const res = await fetch(`/player-stats?player_id=${currentPlayerId}&season=${season}&fields=${selectedStats}`);
    const data = await res.json();
  
    
    const container = document.createElement("div");
    container.className = "statBox";
  
    
    const heading = document.createElement("div");
    heading.style.display = "flex";
    heading.style.alignItems = "center";
    heading.style.gap = "10px";


    const nameText = document.createElement("h4");
    nameText.innerText = `${currentPlayerName} – ${season}`;

   
    heading.appendChild(nameText);
  
    const list = document.createElement("ul");

    // label update for both batting and pitching
    for (let stat in data) {
    const li = document.createElement("li");
    const label = statLabels[stat] || pitchingStatLabels[stat] || stat;
    li.innerText = `${label}: ${data[stat]}`;
    list.appendChild(li);
    }
  
    // delete button
    const removeBtn = document.createElement("button");
    removeBtn.innerText = "Remove";
    removeBtn.onclick = () => container.remove();
  
    // append stuff
    container.appendChild(heading);
    container.appendChild(list);
    container.appendChild(removeBtn);
    document.getElementById("statResults").appendChild(container);
  }