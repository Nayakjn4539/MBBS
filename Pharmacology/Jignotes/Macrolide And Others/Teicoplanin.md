---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 994
---

# Teicoplanin

Teicoplanin is a broad-spectrum glycopeptide antibiotic closely related to [[vancomycin]]. It exerts its bactericidal effects by inhibiting bacterial cell wall synthesis, leading to the death of susceptible gram-positive organisms.

#### **Indications and Clinical Uses**
Teicoplanin is primarily used to treat severe, resistant gram-positive infections. Its major indications include:
*   **Enterococcal endocarditis**: Administered in combination with [[gentamicin]] to achieve synergistic bacterial killing.
*   **[[Staphylococcal infections|MRSA]] infections**: Highly effective against methicillin-resistant Staphylococcus aureus.
*   **Streptococcal infections**: Specifically targeted at penicillin-resistant streptococcal infections.
*   **Infections Of Bone**: Penetrates bone and joint tissue adequately to treat deep-seated bone infections.
*   **[[Prophylactic Use of Antimicrobials#Surgical Prophylaxis|Surgical prophylaxis]]**: Serves as a viable alternative to vancomycin for perioperative prophylaxis, especially in environments with high MRSA prevalence or in patients allergic to beta-lactam antibiotics.

#### **Administration and Dosage**
Unlike vancomycin, which can cause severe tissue necrosis if given intramuscularly, teicoplanin is versatile in its administration routes:
*   **Routes**: Can be given via intravenous injection (i.v.) or intramuscular injection (i.m.). 
*   **Standard Dose**: 400 mg on the first day as a loading dose, followed by a maintenance dose of 200 mg daily.
*   **Severe Infections**: 400 mg every 12 hours for 3 doses (loading phase), followed by 400 mg daily.
*   *Commercial Preparations*: Available as powder for reconstitution under brand names like TARGOCID, TECOPLAN, and TECOCIN (200 mg, 400 mg per vial).

#### **Adverse Effects & Safety Profile**
One of the major clinical advantages of teicoplanin over vancomycin is its significantly improved safety profile regarding infusion-related reactions.
*   **Absence of Red man syndrome**: Rapid intravenous infusion of vancomycin acts directly on mast cells, causing them to release massive amounts of [[histamine]]. This results in intense flushing, erythema, and hypotension known as Red man syndrome. Notably, this pseudoallergic reaction is generally **not** observed with teicoplanin.
*   **Toxicity**: It exhibits a generally lower incidence of nephrotoxicity and [[ototoxicity]] compared to vancomycin, though caution is still required if co-administered with other nephrotoxic drugs (e.g., [[aminoglycosides]]).

> [!warning] Diagram Alert
> flowchart comparing the mechanisms of mast cell degranulation between Vancomycin and Teicoplanin

#### **Comparison: Teicoplanin vs. Vancomycin**

| Feature | Teicoplanin | Vancomycin |
| :--- | :--- | :--- |
| **Antibiotic Class** | Glycopeptide | Glycopeptide |
| **Routes of Administration** | i.v. and i.m. | i.v. (oral only for *[[Clostridium difficile]]*) |
| **Red Man Syndrome** | Rare / Generally absent | Common with rapid infusion |
| **Toxicity Profile** | Lower risk of nephrotoxicity and ototoxicity | Higher risk of nephrotoxicity and ototoxicity |
| **Dosing Frequency** | Once daily (longer half-life) | Multiple times a day (shorter half-life) |

#### **Mnemonic for Teicoplanin**
Remember **TEICO** to easily recall its core pharmacological features:
*   **T** - **T**reats MRSA and Enterococcus
*   **E** - **E**ndocarditis (Used alongside gentamicin)
*   **I** - **I**.V. and **I**.M. routes are both acceptable
*   **C** - **C**ell wall synthesis inhibitor 
*   **O** - **O**steomyelitis treatment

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
