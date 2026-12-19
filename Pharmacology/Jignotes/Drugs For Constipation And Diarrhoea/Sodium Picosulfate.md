---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 834
---

# Sodium Picosulfate

**Sodium picosulfate** is a widely used stimulant laxative or purgative that belongs to the class of diphenylmethane derivatives. It is chemically and pharmacologically related to another popular stimulant laxative, [[bisacodyl]]. 

#### Mechanism of Action
*   **Prodrug Activation:** Sodium picosulfate is administered orally as an inactive prodrug. It bypasses absorption in the upper gastrointestinal tract and reaches the colon unchanged.
*   **Bacterial Hydrolysis:** Within the colon, it is hydrolyzed by local colonic bacteria into its active metabolite.
*   **Mucosal Irritation & Neural Activation:** The active form acts locally to irritate the colonic mucosa and directly activates the myenteric neurones of the [[enteric nervous system]]. 
*   **Increased Motility:** This local irritation and neural activation induce a low-grade inflammatory response, leading to fluid accumulation and stimulation of vigorous intestinal peristalsis for bowel evacuation.

> [!warning] Diagram Alert
> flowchart showing oral ingestion of sodium picosulfate reaching the colon, hydrolysis by colonic bacteria into active form, and subsequent activation of myenteric neurones leading to peristalsis

#### Clinical Indications
*   **Bowel Preparation:** It is extensively used to completely evacuate the bowel prior to diagnostic or surgical procedures such as colonoscopy, radiological imaging (X-rays), and colonic surgery. For this purpose, it is frequently co-administered with a magnesium citrate solution to ensure thorough bowel cleansing.
*   **Constipation:** It serves as a second-line treatment for short-term relief of functional constipation or chronic constipation when osmotic laxatives or bulk-forming agents fail.

#### Pharmacokinetics and Administration
*   **Route:** Oral.
*   **Onset of Action:** It has a delayed onset, typically taking **6 to 12 hours** to produce a bowel movement.
*   **Timing of Dose:** Because of its delayed onset, it is conventionally administered at bedtime to induce an overnight effect and morning evacuation.
*   **Standard Dosage:** 5–10 mg orally at bedtime.
*   *Common Brand Names:* CREMALAX, LAXICARE (tablets), PICOFIT (syrup).

#### Adverse Effects
Since it shares a similar profile with bisacodyl, the adverse effects of sodium picosulfate primarily arise from its irritant nature:
*   **Gastrointestinal:** Abdominal cramps, nausea, and excessive purging/diarrhea leading to fluid and electrolyte deficits.
*   **Hypersensitivity:** Allergic reactions can occur, presenting as skin rashes, [[fixed drug eruption]], and rarely, life-threatening [[Stevens-Johnson syndrome]].
*   **Complications of Chronic Use:** Prolonged use of diphenylmethane derivatives can damage the [[intestinal mucosa]], initiate sustained inflammation, and may lead to colonic ischemia or a non-functioning, atonic colon (cathartic colon). It should generally not be used for more than 10 consecutive days.

#### Summary Profile of Sodium Picosulfate

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Stimulant laxative, Diphenylmethane derivative |
| **Mechanism** | Hydrolyzed by colonic bacteria $\rightarrow$ active form $\rightarrow$ stimulates myenteric neurones |
| **Onset of Action** | 6–12 hours (given at bedtime) |
| **Major Clinical Uses**| Bowel cleansing before colonoscopy/surgery; [[constipation]] |
| **Key Toxicities** | Abdominal cramps, electrolyte imbalance, skin rashes, atonic colon (if abused) |

#### Fun & Easy Mnemonic
Remember the key properties of this drug using the word **PICO**:
*   **P** - **P**rodrug (requires hydrolysis by colonic bacteria)
*   **I** - **I**rritates the mucosa (mechanism of a stimulant laxative)
*   **C** - **C**olonoscopy preparation (often combined with magnesium citrate)
*   **O** - **O**vernight action (takes 6–12 hours; give at bedtime)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
