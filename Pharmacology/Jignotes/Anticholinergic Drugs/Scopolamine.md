---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 78
---

# Scopolamine

### Scopolamine (Hyoscine)

#### Overview and Mechanism of Action
Scopolamine, also known as hyoscine, is a highly effective anticholinergic agent and antimuscarinic agent. 
*   **Mechanism of Action:** It acts as a competitive antagonist at [[muscarinic receptors]], preventing the binding of [[acetylcholine]] and thereby interrupting parasympathetic innervation. 
*   **Chemical Property:** It is highly lipid soluble, allowing it to easily cross the Blood-Brain Barrier to exert central effects. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of competitive antagonism at muscarinic receptors by scopolamine and its downstream effects on the vestibular apparatus and central nervous system

#### Pharmacokinetics and Administration
The pharmacokinetic profile of scopolamine makes it uniquely suited for continuous, long-term delivery methods:
*   **Route of Administration:** It is most commonly administered via a transdermal patch applied behind the ear, which helps reduce systemic side effects.
*   **Absorption Rate:** It has a slow absorption profile. Therefore, the transdermal patch must be applied 4 to 5 hours before the anticipated need (e.g., the night before travel) to ensure therapeutic blood levels are reached.
*   **Duration of Action:** A single transdermal patch delivers the medication constantly over a period of 3 days.

#### Clinical Indications
Scopolamine is utilized across several clinical scenarios, primarily driven by its vestibular and smooth muscle effects.

| Clinical Indication | Details / Context |
| :--- | :--- |
| **[[Motion Sickness]]** | It is a primary drug of choice for the prevention of motion-induced nausea and vomiting. |
| **[[Vertigo]]** | Used in the management of inner ear disease and associated vertigo. |
| **Nausea and Vomiting** | Highly effective against general nausea and vomiting mediated by central muscarinic pathways. |
| **Gastrointestinal Spasms** | Acts as an effective anti-spasmodic to relieve smooth muscle contractions in the gut. |
| **Narcoanalysis** | Historically and clinically used in controlled psychiatric or forensic settings (often formulated as scopolamine hydrochloride) to obtain information from subjects unwilling to provide it. |

#### Adverse Effects
Because it blocks muscarinic receptors systemically, scopolamine produces classic anticholinergic side effects. The use of a transdermal patch mitigates some, but not all, of these issues. 

*   **Central Nervous System:** [[Sedation]], drowsiness, and headache.
*   **Gastrointestinal:** Dry mouth ([[xerostomia]]) and [[constipation]].
*   **Ocular:** Blurred vision.
*   **Renal/Genitourinary:** [[Urinary retention]].
*   **Cardiovascular:** Palpitations and other cardiovascular actions.

#### Mnemonic for Scopolamine Side Effects
To remember the primary side effects of Scopolamine, remember that it **SCOOPS** up your body's moisture and energy:
*   **S** - **Sedation**
*   **C** - **Constipation** / **Cardiovascular actions** (Palpitations)
*   **O** - **Ocular issues** (Blurred vision)
*   **O** - **Oral dryness** (Dry mouth)
*   **P** - **Pee retention** (Urinary retention)
*   **S** - **Spasm relief** (Therapeutic effect: Anti-spasmodic)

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
