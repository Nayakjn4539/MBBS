---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 775
---

# Magnesium Hydroxide

**Class:** Nonsystemic Antacid / Osmotic Laxative

#### Mechanism of Action
*   **Acid Neutralization:** Magnesium Hydroxide is a weak base that directly reacts with and partially neutralizes Gastric Acid (Hydrochloric Acid or HCl) in the stomach lumen.
*   **Mucosal Protection:** By increasing the gastric pH, it prevents the activation of Pepsinogen to [[Pepsin]], effectively protecting the Gastric Mucosa from acid-peptic damage.
*   **Osmotic Effect (Bowel):** In the lower gastrointestinal tract, unabsorbed magnesium salts draw water into the intestinal lumen via osmosis, functioning as an Osmotic Purgative or Laxative.

> [!warning] Diagram Alert
> Flowchart illustrating the dual action of Magnesium Hydroxide: Phase 1 in the stomach (chemical neutralization of HCl) and Phase 2 in the intestines (osmotic water retention leading to laxative effect)

#### Clinical Indications
1.  **[[Peptic Ulcer Disease]] (PUD):** Provides rapid, symptomatic relief of Epigastric Pain and discomfort.
2.  **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Used for occasional or intercurrent relief of heartburn and acid regurgitation.
3.  **[[Constipation]]:** Utilized as an Osmotic Laxative (purgative) for atonic or sluggish bowel movements.

#### Dosage and Administration
*   **Oral Dose:** 0.4–1.0 g per day.
*   **Administration Timing:** Antacids are generally taken 30 minutes after food or 1 hour before food. 

#### Adverse Effects
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]:** The most prominent and dose-limiting adverse effect of Magnesium Hydroxide is diarrhea, driven by its osmotic properties in the gut.
*   **[[Hypermagnesemia]]:** Systemic absorption is minimal; however, in patients with severe [[Acute renal failure|Renal Failure]], magnesium can accumulate and lead to systemic toxicity (neuromuscular and cardiovascular depression).

#### Combination Therapy (The "Antacid Balancing Act")
Because Magnesium salts cause diarrhea and Aluminum salts cause constipation, they are frequently formulated together in fixed-dose combinations to preserve normal bowel function and neutralize each other's gastrointestinal side effects. 

*Mnemonic:* 
**Mg** = **M**oves **g**uts (Diarrhea)
**Al** = **A**ll **l**ocked up (Constipation)

| **Antacid Component** | **Primary GI Side Effect** | **Therapeutic Rationale for Combination** |
| :--- | :--- | :--- |
| **Magnesium Hydroxide** | Diarrhea | Fast acting, high neutralizing capacity. Counters the constipating effect of Aluminum. |
| **Aluminum Hydroxide** | Constipation | Slower acting, provides a prolonged effect. Counters the laxative effect of Magnesium. |

*   **Commercial Examples:** Frequently combined with Methylpolysiloxane / Simethicone (an antifoaming agent to relieve gas) or Oxethazaine (a topical anesthetic for inflamed mucosa).

#### Drug Interactions
*   **Altered Drug Absorption:** By raising the gastric pH, Magnesium Hydroxide can reduce the absorption of drugs that require an acidic environment for optimal dissolution.
*   **Chelation:** Magnesium ions can form insoluble complexes with specific medications (e.g., [[Tetracyclines]], [[Fluroquinolones|Fluoroquinolones]], Iron Supplements), significantly reducing their systemic bioavailability.
*   **Timing Precaution:** Maintain a strict 2-hour gap between the administration of Magnesium Hydroxide and other systemic medications to prevent interaction failures.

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
