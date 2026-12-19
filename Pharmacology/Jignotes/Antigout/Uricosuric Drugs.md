---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 200
---

# Uricosuric Drugs

Uricosuric drugs are a class of medications primarily used to lower serum urate levels by increasing the renal excretion of [[Uric Acid Synthesis Inhibitors|uric acid]]. They are fundamental in the management and prophylaxis of chronic gout but have specific limitations and precautions regarding their use. 

The primary agents in this class include:
1. **Probenecid**
2. **Sulfinpyrazone**
3. **Lesinurad**

> [!warning] Diagram Alert
> Flowchart illustrating the renal handling of uric acid at the proximal convoluted tubule, highlighting the site of action of URAT1 and its inhibition by uricosuric agents

#### Mechanism of Action
*   Under normal physiological conditions, most of the filtered uric acid is reabsorbed in the [[proximal convoluted tubule]] of the kidney.
*   Uricosuric drugs act by competitively inhibiting the urate transporter (**URAT**) located on the luminal membrane of the proximal convoluted tubule.
*   This inhibition prevents the reabsorption of uric acid back into the bloodstream, thereby promoting its excretion in the urine and effectively lowering serum urate levels.

#### Clinical Indications
*   **Chronic Gout Prophylaxis:** Indicated to lower serum urate levels and prevent recurrent gout attacks.
*   **Adjuvant Therapy:** Probenecid is historically used alongside [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] to prolong the half-life and maintain high serum levels of the antibiotic (by competitively inhibiting its renal tubular secretion).

#### Contraindications and Precautions
*   **Acute Gouty Flare:** These agents are *not* indicated during an acute gouty flare and should **never** be started until after the complete resolution of an acute attack. Starting them during a flare can mobilize urate stores and drastically worsen the acute inflammation.
*   **Renal Insufficiency:** Uricosuric drugs like probenecid and sulfinpyrazone are ineffective in the presence of renal insufficiency (typically when GFR < 30-50 mL/min). 
*   **Nephrolithiasis:** Because they increase the concentration of uric acid in the urine, they increase the risk of developing urate stones. 
    *   *Clinical Pearl:* Patients must be advised to maintain high fluid intake and urine may need to be alkalinized to prevent stone formation.

#### Important Drug Interactions

| Interacting Drug | Consequence | Mechanism/Rationale |
| :--- | :--- | :--- |
| **[[Aspirin#Aspirin\|Aspirin]]** / **[[Aspirin (Acetyl Salicylic Acid)\|Salicylates]]** | Decreased uricosuric efficacy | Low-dose salicylates compete with uricosuric drugs at the renal tubules, antagonizing their ability to excrete uric acid. |
| **Penicillin** / **Cephalosporins** | Increased antibiotic toxicity/efficacy | Probenecid blocks the tubular secretion of these beta-lactam antibiotics, increasing their plasma concentration and prolonging their half-life. |

#### Easy to Remember Mnemonic
To remember the key characteristics of Probenecid, remember **PRO**:
*   **P** - **P**revents uric acid reabsorption.
*   **R** - **R**enal insufficiency makes it ineffective.
*   **O** - **O**nly use after the acute gouty flare is **O**ver.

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
