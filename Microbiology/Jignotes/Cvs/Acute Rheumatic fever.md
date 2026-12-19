---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 482
Date: 2026-08-30
Time: 20:18
video link:
---

# Acute Rheumatic fever

### Etiology and Overview
Acute Rheumatic Fever (ARF) is a severe, post-infectious, non-suppurative complication of [[Streptococcus pyogenes]] (Group A Beta-Hemolytic Streptococcus or GABHS) pharyngitis. 
*   It typically develops 2–3 weeks after an untreated streptococcal sore throat.
*   **Rheumatogenic strains:** Infection is strongly associated with specific M protein serotypes (e.g., M1, M3, M5, M18).

### Pathogenesis
The exact pathogenesis is complex, but it is primarily driven by an autoimmune response triggered by a previous infection. Prior sensitization is essential.

*   **Autoimmune Theory (Molecular Mimicry):** Antibodies produced against streptococcal antigens cross-react with human tissue antigens due to structural similarities.
    *   Streptococcal hyaluronic acid capsule cross-reacts with the synovial fluid of joints.
    *   Cell wall C carbohydrate cross-reacts with cardiac valves.
    *   M protein cross-reacts with the myocardium.
*   **Cytotoxicity Theory:** Streptococcal toxins (like Streptococcal pyrogenic exotoxin) and enzymes (like Streptolysin O) exhibit direct cytotoxicity toward human cardiac cells.

> [!warning] Diagram Alert
> Pathogenesis of acute rheumatic fever showing molecular mimicry between streptococcal antigens and host tissues

### Clinical Manifestations
ARF is a systemic illness that predominantly affects the heart, joints, skin, and brain. 
*   **Cardiac Lesions:** Includes the degeneration of heart valves and the formation of characteristic inflammatory myocardial lesions known as Aschoff nodules.
*   **Course:** The disease often has a progressive or static course and repeated attacks are very common.

### Diagnosis: Modified Jones Criteria
The diagnosis of ARF is established using the Modified Jones Criteria. A positive diagnosis requires the presence of **2 Major manifestations** OR **1 Major + 2 Minor manifestations**, strictly accompanied by **supporting evidence of a previous streptococcal infection**.

#### Major Manifestations
*Mnemonic to remember the major criteria:* **JONES**
*   **J**oints: Migrating polyarthritis (flitting joint pain).
*   **O** (Heart-shaped): Pancarditis (inflammation of all layers of the heart, presenting with regurgitation murmurs).
*   **N**odules: Subcutaneous nodules (firm, painless, and mobile nodules under the skin).
*   **E**rythema: [[Rheumatic Fever|Erythema marginatum]] (a non-pruritic skin rash characterized by red margins and a pale center).
*   **S**ydenham's chorea: CNS manifestation presenting as involuntary, purposeless movements of the head and neck.

#### Minor Manifestations
*   **Clinical findings:** [[Fever]] (≥38°C) and Arthralgia (monoarthralgia).
*   **Laboratory findings:** Elevated acute phase reactants, specifically ESR (ESR) or [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP).
*   **ECG findings:** Prolonged P-R interval.

#### Supporting Evidence of Previous Streptococcal Infection
*   Elevated or rising titers of Antistreptolysin O (ASO) or Anti-DNase B antibodies. *(Note: ASO titers are significantly much higher in patients with ARF than in uncomplicated GAS infections).*
*   A positive throat culture for *Streptococcus pyogenes*.
*   A positive rapid antigen test for GABHS.
*   Recent clinical history of [[Streptococcal infections|Scarlet fever]].

> [!warning] Diagram Alert
> Clinical manifestations of acute rheumatic fever based on the modified Jones criteria

### Differential Diagnosis
It is crucial to differentiate ARF from other non-suppurative complications of *Streptococcus pyogenes*, primarily Acute Glomerulonephritis (AGN).

| Feature | Acute Rheumatic Fever | Acute Glomerulonephritis |
| :--- | :--- | :--- |
| **Primary site of infection** | Throat | Throat or skin |
| **Prior sensitization** | Essential | Not necessary |
| **Infecting Serotypes** | Any throat infection (M1, M3, M5, M18) | Pyoderma types (49, 52-55, 57-61) and throat types (12, 1, 25, 4, 3) |
| **Immune response** | Marked | Moderate |
| **Complement level** | Unaffected | Lowered |
| **Repeated attacks** | Common | Absent |
| **Disease Course** | Progressive or static | Spontaneous resolution |
| **Prognosis** | Variable | Good |
| **Penicillin prophylaxis** | Essential | Not indicated |

### Treatment and Management
*   **Antibiotic Therapy:** The drug of choice (DOC) to eradicate carriage of the organism is [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] or [[Amoxicillin]]. For penicillin-allergic patients, [[Erythromycin]] is indicated.
*   **Long-term Prophylaxis:** Since repeated attacks are common and cause progressive cardiac damage, long-term Penicillin prophylaxis is absolutely essential.
*   **Endocarditis Prevention:** Patients who develop structural damage, such as rheumatic or sclerotic valvular disease, require prophylactic antibiotics prior to dental procedures to prevent [[Infective endocarditis]] caused by organisms like [[Alpha-hemolytic Streptococci#Viridans Streptococci|Viridans streptococci]].

---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
