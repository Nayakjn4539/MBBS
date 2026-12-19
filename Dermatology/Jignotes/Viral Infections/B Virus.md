---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 80
---
# B Virus

### **B Virus (Herpesvirus simiae)**

**Overview and Etiology**
B virus, systematically known as Herpesvirus simiae, is a double-stranded Oncogenic DNA Virus that belongs to the herpesvirus group. It replicates within the cell nucleus and shares many structural and biological characteristics with human [[herpes simplex virus]] ([[HSV Infection|HSV]]). 

**Epidemiology and Transmission**
*   **Natural Host:** The virus is endemic in Asiatic Old World monkeys, predominantly macaques. It can also infect other monkey species housed in close proximity to infected macaques.
*   **Animal Presentation:** In macaques, it causes a recurrent vesicular eruption analogous to HSV in humans. The virus is actively shed from the conjunctiva, oral mucosa, and urogenital area.
*   **Human Transmission:** Humans act as accidental hosts. Infection typically occurs through a **bite**, **scratch**, or direct contamination with bodily fluids from an animal shedding the virus. 
*   **At-Risk Populations:** Animal handlers, laboratory workers, and researchers are at the highest risk.
*   **Rare Routes:** Respiratory transmission and human-to-human contact spread have been uncommonly reported.

> [!warning] Diagram Alert
> flowchart illustrating the transmission cycle of b virus from macaques to humans via bite/scratch, followed by the timeline of systemic and neurologic dissemination

**Clinical Features**
The clinical presentation in humans begins shortly after exposure and can rapidly progress to severe systemic and neurologic illness. 

*   **Local Cutaneous Signs (Site of Inoculation):**
    *   Appears within a few days of the bite or scratch.
    *   Characterized by vesicles, erythema, [[edema]], and localized [[tissue necrosis]].
*   **Systemic Symptoms:**
    *   [[Fever]].
    *   Enlarged and tender regional lymph nodes (regional lymphadenopathy).

**Neurologic Progression**
A hallmark of human B virus infection is its rapid and devastating progression to the [[central nervous system]]. The neurologic descent happens in three distinct phases:

| Disease Phase | Anatomic Site | Clinical Manifestations |
| :--- | :--- | :--- |
| **Phase 1** | Peripheral Nerves | Localized dysesthesia and paresthesia near the site of inoculation. |
| **Phase 2** | Spinal Cord | Myelitis, rapidly progressing to ascending paralysis accompanied by hyporeflexia. |
| **Phase 3** | Brain | [[Arboviral Encephalitis\|Encephalitis]], decreased consciousness, [[seizures]], and respiratory depression. |

**Prognosis and Treatment**
*   **Prognosis:** The condition carries a remarkably high mortality rate. Historical data indicates that 15 out of 22 reported patients died from the infection. Furthermore, patients who survive the encephalitis phase are typically left with severe and permanent neurologic sequelae. 
*   **Pharmacologic Treatment:** [[Influenza#Antiviral Therapy|Antiviral therapy]] must be initiated aggressively.
    *   **[[Acyclovir]]** or **[[Valganciclovir|ganciclovir]]** are the primary antiviral agents utilized.
    *   *Note:* While these medications have been successful in salvaging some patients, others have died despite receiving aggressive antiviral treatment.

**Mnemonic for Clinical Recall**
To remember the clinical course and key features of B Virus, think of **B-VIRUS**:
*   **B** - **Bite** or scratch from a macaque
*   **V** - **Vesicles** at the site of inoculation
*   **I** - **Inflammation** of regional lymph nodes (tender lymphadenopathy)
*   **R** - **Radiculopathy** and paresthesia (peripheral nerve phase)
*   **U** - **Upward** ascending paralysis (spinal cord phase)
*   **S** - **Seizures** and altered mental status (brain phase)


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
