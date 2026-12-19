---
status: pending
tags: []
subject: Pathology
topic: Spirochete Infections
up: 290
---

# Lyme Disease

### Etiology and Transmission
*   **Causative Organisms:** Lyme Disease is caused by Spirochete bacteria of the genus *Borrelia*.
    *   *[[Borrelia burgdorferi]]* (most common cause in the United States).
    *   *Borrelia afzelii* and *Borrelia garinii* (endemic causes in Europe and Asia).
*   **Vectors:** Transmitted to humans via the bite of an infected *Ixodes tick* (deer tick or sheep tick).
*   **Reservoirs:** The primary reservoirs are rodents (such as the white-footed mouse) and birds (specifically for *B. garinii*). 

### Clinical Stages and Pathophysiology
Lyme Disease is a multi-systemic illness that progresses through three clinically recognizable phases:

| Stage | Timeframe | Clinical Features & Pathophysiology |
| :--- | :--- | :--- |
| **Stage 1: Early Localized Disease** | Days to Weeks | Spirochetes multiply and spread locally in the dermis at the tick bite site. The hallmark lesion is **Erythema migrans** (an expanding area of redness, often with a pale center or "bulls-eye" appearance). Often accompanied by fever and lymphadenopathy. The rash typically disappears spontaneously in 4 to 12 weeks. |
| **Stage 2: Early Disseminated Disease** | Weeks to Months | Characterized by hematogenous spread of the spirochetes. Patients develop secondary skin lesions, generalized lymphadenopathy, and migratory joint and muscle pain. Central nervous system involvement manifests as **Aseptic meningitis** and **Cranial nerve palsy** (classically the facial nerve). Cardiac involvement includes **[[Cardiac arrhythmias]]** and [[Myocarditis]]. In Europe, *B. afzelii* can cause *Borrelial lymphocytoma* (a blue-red swelling of the earlobe or nipple). |
| **Stage 3: Late Disseminated Disease** | Months to Years | This is a persistent, immune-mediated phase. Features include severe, chronic **[[Lyme arthritis]]** with damage to large joints. Neurological complications include **Encephalopathy** and **Polyneuropathy**. |

### Morphology and Histopathology
The inflammatory lesions in Lyme disease are primarily triggered by the host immune response, specifically [[T cells]] and [[Cytokines|cytokines]].

*   **Skin Lesions (*Erythema migrans*):** Characterized by dermal [[edema]] and a dense lymphoplasmacytic infiltrate.
*   **Lyme Arthritis:**
    *   *Early phase:* The synovium strongly resembles early [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]. It displays villous hypertrophy, lining-cell hyperplasia, and an abundant sub-synovial infiltrate composed of [[lymphocytes]] and plasma cells. 
    *   *Distinctive feature:* The presence of a localized arteritis that produces *onionskin-like lesions*, which morphologically resemble the vascular lesions seen in [[Systemic lupus erythematosus]].
    *   *Late phase:* Chronic inflammation leads to extensive erosion of the articular cartilage in large joints.
*   **Central Nervous System:**
    *   **Lyme meningitis**: The [[cerebrospinal fluid]] (CSF) becomes hypercellular due to a marked lymphoplasmacytic infiltrate and contains anti-spirochete IgGs. 
    *   **Brain Parenchyma**: Shows focal proliferation of microglia with scattered spirochetal organisms.
*   **Heart:**
    *   **Myocarditis**: Typically manifests as a self-limited conduction system disorder (e.g., atrioventricular block) characterized by inflammation and myocyte damage that may temporarily require a pacemaker.

> [!warning] Diagram Alert
> Flowchart depicting the three stages of Lyme Disease timeline from tick bite to early localized, early disseminated, and late disseminated disease with organ-specific symptoms

### Laboratory Diagnosis
*   **Serology:** The primary method of clinical diagnosis. *Borrelia*-specific antibodies are typically produced 2 to 4 weeks after the initial infection.
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Can be performed on infected tissues or CSF for detecting spirochetal DNA, especially useful in complex cases or atypical presentations.

### Mnemonic
To easily recall the major manifestations and complications of Lyme disease, remember **FACE**:
*   **F**acial nerve palsy (Stage 2)
*   **A**rthritis (Stage 3)
*   **C**ardiac block / arrhythmias (Stage 2)
*   **E**rythema migrans (Stage 1)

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
