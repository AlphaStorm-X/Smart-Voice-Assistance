// ===========================
// Section Navigation
// ===========================
function showSection(id) {
    document.querySelectorAll('.section').forEach(sec => sec.style.display = 'none');
    document.getElementById(id).style.display = 'block';
}

// ===========================
// Fetch API Data
// ===========================
async function fetchLogs() {
    try {
        const response = await fetch('/api/logs');
        const data = await response.json();
        const logList = document.getElementById('logList');
        logList.innerHTML = '';
        data.forEach(log => {
            const li = document.createElement('li');
            li.textContent = `${log.timestamp} - ${log.user}: "${log.command}" → ${log.response}`;
            logList.appendChild(li);
        });
    } catch (error) {
        console.error("Error fetching logs:", error);
    }
}

async function fetchUsers() {
    try {
        const response = await fetch('/api/top_users');
        const data = await response.json();
        const userList = document.getElementById('userList');
        userList.innerHTML = '';
        data.forEach(user => {
            const li = document.createElement('li');
            li.textContent = `${user.username} - Commands: ${user.commands_count}`;
            userList.appendChild(li);
        });
    } catch (error) {
        console.error("Error fetching users:", error);
    }
}

async function fetchReminders() {
    try {
        const response = await fetch('/api/reminders');
        const data = await response.json();
        const reminderList = document.getElementById('reminderList');
        reminderList.innerHTML = '';
        data.forEach(rem => {
            const li = document.createElement('li');
            li.textContent = `${rem.user}: "${rem.task}" at ${rem.remind_time}`;
            reminderList.appendChild(li);
        });
    } catch (error) {
        console.error("Error fetching reminders:", error);
    }
}

// ===========================
// Chart Rendering
// ===========================
let commandsChart, topWordsChart;

async function fetchCharts() {
    try {
        const response = await fetch('/api/analytics');
        const data = await response.json();

        // Commands over time (Line chart)
        const ctx1 = document.getElementById('commandsOverTime').getContext('2d');
        if (commandsChart) commandsChart.destroy();
        commandsChart = new Chart(ctx1, {
            type: 'line',
            data: {
                labels: data.commands_over_time.dates,
                datasets: [{
                    label: 'Commands per Day',
                    data: data.commands_over_time.counts,
                    backgroundColor: 'rgba(66, 133, 244,0.2)',
                    borderColor: 'rgba(66, 133, 244,1)',
                    borderWidth: 2,
                    tension: 0.4,
                    fill: true,
                    pointRadius: 5,
                    pointBackgroundColor: 'rgba(66, 133, 244,1)',
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: true, position: 'top' },
                    tooltip: { mode: 'index', intersect: false }
                },
                interaction: { mode: 'nearest', axis: 'x', intersect: false },
                scales: {
                    x: { title: { display: true, text: 'Date' } },
                    y: { title: { display: true, text: 'Commands Count' }, beginAtZero: true }
                }
            }
        });

        // Top Words (Horizontal Bar Chart)
        const ctx2 = document.getElementById('topWordsChart').getContext('2d');
        if (topWordsChart) topWordsChart.destroy();
        topWordsChart = new Chart(ctx2, {
            type: 'bar',
            data: {
                labels: data.top_words.words,
                datasets: [{
                    label: 'Top Words in Commands',
                    data: data.top_words.counts,
                    backgroundColor: data.top_words.words.map((_, i) => `rgba(${50+i*10}, 150, 219, 0.7)`),
                    borderColor: data.top_words.words.map((_, i) => `rgba(${50+i*10}, 150, 219, 1)`),
                    borderWidth: 1
                }]
            },
            options: {
                indexAxis: 'y',
                responsive: true,
                plugins: { legend: { display: true, position: 'top' } },
                scales: { x: { beginAtZero: true } }
            }
        });

    } catch (error) {
        console.error("Error fetching charts:", error);
    }
}

// ===========================
// Auto Refresh
// ===========================
async function refreshDashboard() {
    await fetchLogs();
    await fetchUsers();
    await fetchReminders();
    await fetchCharts();
}

// Initial load
refreshDashboard();

// Refresh every 5 seconds
setInterval(refreshDashboard, 5000);
// ===== smart.js integrated =====

// Show sections
function showSection(id) {
    const sections = document.querySelectorAll('main .section');
    sections.forEach(sec => sec.style.display = 'none');
    document.getElementById(id).style.display = 'block';

    const buttons = document.querySelectorAll('nav button');
    buttons.forEach(btn => btn.classList.remove('active'));
    document.querySelector(`nav button[onclick="showSection('${id}')"]`).classList.add('active');
}
showSection('logs');

// ===== Fetch Command Logs =====
async function loadLogs(){
    const res = await fetch('/api/logs');
    const data = await res.json();
    const logList = document.getElementById('logList');
    logList.innerHTML = '';
    data.forEach(item=>{
        const li = document.createElement('li');
        li.textContent = `${item.user_id} | ${item.command} | ${item.timestamp}`;
        logList.appendChild(li);
    });
}
loadLogs();

// ===== Fetch Reminders =====
async function loadReminders(){
    const res = await fetch('/api/reminders');
    const data = await res.json();
    const reminderList = document.getElementById('reminderList');
    reminderList.innerHTML = '';
    data.forEach(item=>{
        const li = document.createElement('li');
        li.textContent = `${item.user_id} | ${item.task} | ${item.remind_time}`;
        reminderList.appendChild(li);
    });
}
loadReminders();

// ===== Fetch Top Users =====
async function loadTopUsers(){
    const res = await fetch('/api/top-users');
    const data = await res.json();
    const userList = document.getElementById('userList');
    userList.innerHTML = '';
    data.forEach(item=>{
        const li = document.createElement('li');
        li.textContent = `${item.username} - ${item.commands_used} commands`;
        userList.appendChild(li);
    });
}
loadTopUsers();

// ===== Fetch Analytics & Update Charts =====
async function loadAnalytics(){
    const res = await fetch('/api/analytics');
    const data = await res.json();
    console.log(data); // You can now populate charts dynamically
}
loadAnalytics();
