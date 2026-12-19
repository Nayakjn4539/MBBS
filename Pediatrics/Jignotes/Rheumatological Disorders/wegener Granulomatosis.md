---
status: pending
tags: []
subject: Pediatrics
topic: Rheumatological Disorders
up: 450
Date: 2026-06-29
Time: 17:27
video link:
---

# wegener Granulomatosis

### [[Granulomatosis with Polyangiitis]] (Formerly Wegener Granulomatosis)

**Definition and Overview**
Granulomatosis with Polyangiitis (GPA) is a rare granulomatous vasculitis in the pediatric age group. It is characterized by necrotizing granulomatous angiitis that primarily targets small vessels, having a strong predilection for the respiratory tract and kidneys. 

**Clinical Features**
The clinical presentation is broad and often associated with prominent constitutional symptoms (such as fever and severe malaise).

*   **Upper Respiratory Tract Involvement:**
    *   Sinusitis.
    *   [[Etiology and Management of Epistaxis|Epistaxis]] (nosebleeds).
    *   Nasal mucosal ulceration which is characteristically associated with perforation of the nasal septum.
    *   [[Hearing loss]].
*   **Lower Respiratory Tract Involvement:**
    *   Cough.
    *   [[Haemoptysis]].
    *   Pleuritis.
*   **Renal Involvement:**
    *   [[Glomerulonephritis]] is encountered in about half of the patients.
    *   The renal disease is rapidly progressive and will lead to [[Acute renal failure|renal failure]] if not promptly treated.
*   **Cutaneous Manifestations:**
    *   Cutaneous vasculitis presenting as deep skin ulcers primarily located on the face and legs, though other body sites may also be involved.

> [!warning] Diagram Alert
> Flowchart illustrating the classic clinical triad of upper respiratory, lower respiratory, and renal manifestations in Granulomatosis with Polyangiitis

**Laboratory Investigations and Diagnosis**
The diagnosis relies on a combination of classical clinical features and specific autoantibody testing.

| Investigation                                                                          | Finding & Interpretation                                               |
| :------------------------------------------------------------------------------------- | :--------------------------------------------------------------------- |
| **c-ANCA (anti-neutrophil cytoplasmic antibodies)**                                    | The presence of c-ANCA is virtually pathognomonic for this disorder.   |
| **[[Erythrocyte Sedimentation Rate]] (ESR)**                                           | Markedly elevated, reflecting severe systemic inflammation.            |
| [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis\|Rheumatoid Factor]] (RF) | Can be positive in some patients, though it is a non-specific finding. |

**Mnemonic for Granulomatosis with Polyangiitis: "C-ANCA"**
*   **C** - **C**ough and **C**utaneous deep ulcers
*   **A** - **A**irway involvement (Upper: Sinusitis/Epistaxis; Lower: Haemoptysis)
*   **N** - **N**asal septum perforation and **N**ecrotizing granulomas
*   **C** - **C**onstitutional symptoms
*   **A** - **A**cute rapidly progressive Glomerulonephritis

**Management and Treatment**
Without treatment, this is historically a fatal condition, but modern aggressive therapy has vastly improved the prognosis and provides a satisfactory long-term outlook.

1.  **Corticosteroids:** High-dose steroid therapy is a mainstay, usually initiated as methylprednisolone pulses followed by maintenance oral prednisolone.
2.  **Immunosuppressive Agents:** [[Cyclophosphamide]] is routinely used in combination with steroids for remission induction.
3.  **Biologics and Adjuncts:**
    *   **[[Rituximab]]:** Intravenous administration of this monoclonal antibody has been found to be highly useful.
    *   **[[Immunoglobulins|Intravenous Immunoglobulin]] (IVIg):** Occasionally used in specific or refractory clinical scenarios.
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
