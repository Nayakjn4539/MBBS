---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 978
---

# Lyme Arthritis

### Lyme Disease and Lyme Arthritis

**[[Lyme disease]]** is a common arthropod-borne illness that can present as a localized infection or disseminate systemically, with a strong tendency to cause **persistent chronic arthritis** in its later stages. 

#### Aetiology and Transmission
*   **Causative Organisms:** Caused by **spirochetes** of the genus *Borrelia*.
    *   *[[Borrelia burgdorferi]]* (primary agent in the United States).
    *   *Borrelia afzelii* and *Borrelia garinii* (common in Europe and Asia).
*   **Vectors:** Transmitted to humans by the bite of infected **Ixodes deer ticks**.
*   **Reservoirs:** Rodents (and birds for *B. garinii*) serve as the primary animal reservoirs.

#### Pathogenesis
*   Once introduced into the skin via a tick bite, the **spirochetes** multiply and spread locally in the dermis.
*   The organisms subsequently undergo **hematogenous spread** to seed multiple organ systems, including the joints, heart, and central nervous system.
*   The late-stage inflammatory lesions, particularly **Lyme arthritis**, are primarily triggered by the host's own **[[T cells]]** and the subsequent release of **[[Cytokines|cytokines]]**.
*   **Borrelia-specific antibodies** are typically produced by the host 2 to 4 weeks after the initial infection.

#### Clinical Stages of Lyme Disease
The disease classically progresses through three distinct clinical phases, eventually leading to musculoskeletal involvement.

| Stage | Timeline | Key Clinical Features |
| :--- | :--- | :--- |
| **Early Localized Disease** | Days to weeks | Characterized by an expanding area of redness at the tick bite site, often with a pale center, known as **erythema migrans**. May be accompanied by fever and **lymphadenopathy**. Rash resolves spontaneously in 4 to 12 weeks. |
| **Early Disseminated Disease** | Weeks to months | Features widespread systemic spread. Manifests as secondary skin lesions, **migratory joint pain**, and **muscle pain**. Neurologic issues include **meningitis** and **cranial nerve palsy** (e.g., **facial nerve palsy**). Cardiac involvement can manifest as **[[myocarditis]]** leading to **[[cardiac arrhythmias]]** and conduction blocks. |
| **Late Disseminated Disease** | Months to years | Manifests primarily as **late musculoskeletal disease** and **late neurological disease**. The hallmark is persistent, **chronic arthritis** (Lyme Arthritis), usually affecting large joints like the knee. |

> [!warning] Diagram Alert
> flowchart showing the three clinical stages of lyme disease from localized skin infection to late disseminated chronic arthritis

#### Pathological Findings
*   **Central Nervous System:** Shows focal proliferation of **microglia** with scattered organisms. May present with **aseptic meningitis** or **polyneuropathies**.
*   **Heart:** Myocarditis characterized by interstitial inflammatory infiltrates; often self-limited but may require a temporary pacemaker due to conduction system disorders.
*   **Joints:** Chronic inflammation triggered by the immune response against the spirochetes, leading to **migratory polyarthritis** initially, and eventually establishing as chronic arthritis.

#### Laboratory Diagnosis
*   **Serology:** The main and most common method of diagnosis. Detects **pathogen-specific antibodies** (IgM and IgG) in the serum.
*   **[[Molecular Diagnostics|Polymerase chain reaction]]** (**[[PCR]]**): Can be performed on infected tissue, blood, or cerebrospinal fluid to detect Borrelia DNA, offering a sensitive diagnostic alternative. 

#### Mnemonic
To easily remember the key features and complications of Lyme disease, remember you have to **BAKE** a Key Lyme pie:
*   **B** - **[[Facial Nerve|Bell's palsy]]** (Facial nerve palsy)
*   **A** - **[[Arthritis]]** (Migratory joint pain progressing to chronic arthritis)
*   **K** - **Kardiac block** (Cardiac arrhythmias/myocarditis)
*   **E** - **Erythema migrans** (The classic targetoid rash)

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
