---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1015
---

# Regimen for Syphillis Treatment

### Treatment Regimens for Syphilis

[[Syphilis]] is a sexually transmitted infection that is highly responsive to antimicrobial therapy. The treatment heavily relies on the stage of the infection and the patient's allergy profile. [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] remains the absolute gold standard and drug of choice for all stages of syphilis, as no antibiotic resistance has been reported against it. 

#### First-Line Therapy: The Gold Standard
The primary treatment for syphilis relies on Benzathine penicillin, a long-acting formulation of Penicillin G. It is highly effective and completely curative in appropriate doses.

| Stage of Syphilis | Recommended Regimen | Notes |
| :--- | :--- | :--- |
| **[[Syphilis\|Primary Syphilis]] & Secondary Syphilis** | **Benzathine penicillin** (Single treatment) | A single treatment is curative. It is the absolute drug of choice unless a severe allergic reaction is present. |
| **Late Syphilis** | **Benzathine penicillin** 2.4 MU weekly for 4 weeks | Requires a prolonged course of therapy to ensure eradication of the pathogen in the later stages of the disease. |
| **Cardiovascular Syphilis & [[Neurosyphilis]]** | **Sodium Penicillin G** 5 MU i.m. 6-hourly for 10–14 days, **followed by** the Late Syphilis regimen | Requires aqueous Sodium Penicillin G for adequate penetration into the [[central nervous system]] (CNS) and tissues, followed by depot penicillin. |

> [!warning] Diagram Alert
> Flowchart detailing the stage-based treatment algorithm for syphilis, branching into primary/secondary, late, and neurosyphilis, including alternative pathways for penicillin-allergic patients

#### Alternative Therapy (For Penicillin-Allergic Patients)
While Penicillin G is the cornerstone of therapy, some patients exhibit severe penicillin allergy (e.g., [[anaphylaxis]]). 
* **Drug of Choice in Allergy:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]] is the recommended alternative drug of choice for treating syphilis in patients who are allergic to penicillin. 

#### Prophylaxis (Post-Exposure / Pre-Exposure)
For individuals who have had recent sexual contact with an infected partner:
* **[[Ampicillin]]** or **Ceftriaxone** can be administered before or immediately after contact as a prophylactic measure to prevent the establishment of the infection.

#### High-Yield Mnemonic
To remember the major indications for **Benzathine penicillin** (the longest-acting penicillin), use the mnemonic **SLY**:
* **S** - Syphilis
* **L** - [[Leptospirosis]]
* **Y** - [[Yaws]]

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
