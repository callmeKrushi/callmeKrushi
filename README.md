<img src="midnight.svg" width="100%" alt="Krushi Koyagura • Python, backend and AI in Hyderabad. ELI runs the night shift." />

<p align="center">
<a href="#quick-tour"><img width="32%" src="nav0.svg" alt="Quick tour" /></a>
<a href="#projects"><img width="32%" src="nav1.svg" alt="Projects" /></a>
<a href="#recruiter"><img width="32%" src="nav2.svg" alt="Recruiter" /></a>
</p>

**Hey, I’m Krushi.** I build Python tools in Hyderabad. ELI’s in charge of the studio while I’m debugging. [Help ELI catch bug #37 ↓](#bug-hunt)

### Projects

<p align="center">
<a href="https://github.com/callmeKrushi/PayRecall"><img width="49%" src="office.svg" alt="PayRecall — open the collections assistant repository" /></a>
<a href="https://github.com/callmeKrushi/Siamese-U-net-Change-detection"><img width="49%" src="orbit.svg" alt="Satellite Vision — open the change detection repository" /></a>
</p>
<p align="center">
<a href="#railway-ai"><img width="49%" src="metro.svg" alt="Railway AI — jump to the manual search example" /></a>
<a href="https://github.com/callmeKrushi/job-application-tracker"><img width="49%" src="board.svg" alt="Job Tracker — open the Python application tracker repository" /></a>
</p>

### Quick tour

**ELI here.** Open a drawer to see what Krushi built. I’ve left a small experiment in each one.

<details>
<summary>🧾 <b>PayRecall</b> · Same invoice, different memory</summary>

An invoice is 12 days overdue. Which follow-up would you send?

<details>
<summary>Memory off</summary>

“Just a reminder that invoice 042 is overdue. Could you confirm a payment date?”

</details>

<details>
<summary>Memory on</summary>

Last month the shared inbox went unanswered. Priya picked up the phone and asked for Friday calls. PayRecall can use a logged outcome like this to recommend calling Priya on Friday.

</details>

[See how PayRecall uses memory →](https://github.com/callmeKrushi/PayRecall)

</details>

<details>
<summary>🛰️ <b>Satellite Vision</b> · Did the city grow?</summary>

Two images show the same block, months apart. The shadows moved and a new roof appeared. Which change matters?

<details>
<summary>Reveal the target</summary>

The new roof. A Siamese U-Net compares features from both images to predict a change mask. A shifted shadow is a good test for false positives.

</details>

[Explore the model →](https://github.com/callmeKrushi/Siamese-U-net-Change-detection)

</details>

<details>
<summary>📋 <b>Job Tracker</b> · Where did that application go?</summary>

You applied to three companies last week. One replied. Find the two that still need a follow-up.

<details>
<summary>Show an example query</summary>

```sql
SELECT company, role
FROM applications
WHERE status = 'Applied'
ORDER BY application_date;
```

The tracker started with JSON files. Moving to SQLite made filtering records a useful way to learn SQL.

</details>

[Open the Python tracker →](https://github.com/callmeKrushi/job-application-tracker)

</details>

#### Railway AI

<details>
<summary>🚇 <b>Try a document search</b> · One character breaks the lookup</summary>

A scanned manual says **M-102**. You search for that exact code and get zero matches.

<details>
<summary>Inspect the scanned text</summary>

The OCR output was **M-1O2**. The middle character is a letter O. That tiny error can keep the right passage out of the answer.

This example illustrates my research question. How do errors in scanned railway documents affect retrieval and the answers generated from those passages?

</details>
</details>

### Recruiter

**Krushi Koyagura** · B.Tech in CSE (AI & ML) · VBIT Hyderabad · Class of 2027

I’m interested in Python backend and applied AI roles. My projects cover customer memory, document retrieval, computer vision and database-backed applications.

<img src="kit.svg" width="100%" alt="Python, FastAPI, SQL, OpenCV, Git and pytest" />

**Certification** · ServiceNow Certified System Administrator

[Message me on LinkedIn ↗](https://www.linkedin.com/in/krushi-koyagura/)　•　[All repositories ↗](https://github.com/callmeKrushi?tab=repositories)　•　[Income prediction project ↗](https://github.com/callmeKrushi/employee-salary-prediction_Krushi-Koyagura)

### Bug hunt

<img width="100%" src="terminal.svg" alt="ELI’s terminal says bug 37 escaped near the coffee." />

**Find bug #37.** Pick a hiding spot. Follow the clues to unlock the studio’s secret room.

<details>
<summary>🖥️ Check behind the monitor</summary>

Just a sticky note. “I follow the steam, then hide where the pages are.”

</details>
<details>
<summary>☕ Lift the coffee mug</summary>

A tiny trail of footprints leads to the bookshelf. A book slides out and reveals two switches.

<details>
<summary>🔴 Press the red switch</summary>

The espresso machine starts up. ELI now runs at 300% speed. Try the other switch.

</details>
<details>
<summary>🔵 Press the blue switch</summary>

**Secret room unlocked.** A terminal is still running. One line looks suspicious.

```python
bugs = [7, 12, 37]
for i in range(len(bugs) - 1):
    print(bugs[i])
```

<details>
<summary>Remove the −1</summary>

🏆 **Certified Debugger** · You caught #37. The loop skipped the last item. ELI suggests writing `for bug in bugs:` next time.

<img width="100%" src="studio.svg" alt="Inside the secret studio with ELI and the rainy Hyderabad skyline." />

</details>
<details>
<summary>Add another print statement inside the loop</summary>

Now you’ve printed 7 and 12 twice. The last item is still out of reach.

</details>
</details>
</details>

<details>
<summary>🎮 Pick up the controller</summary>

You found a replay of Krushi getting an ace, then walking into the next round with his knife out. ELI has marked this footage confidential.

</details>

<br />

<img width="100%" src="night-shift.svg" alt="A snake travels across a December 2026 snapshot of my GitHub contributions. 0 errors. 0 warnings. 37 bugs living rent-free." />
