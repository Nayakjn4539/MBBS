---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 173
---
# Route of Virus entry and virus host Interaction

### Route of Viral Entry

Viruses can enter the human body through various anatomical portals. The specific route largely determines the initial site of infection and subsequent pathogenesis. 

| **Route of Entry** | **Mechanism of Transmission** | **Examples of Viruses** |
| :--- | :--- | :--- |
| **Respiratory Tract** | Inhalation of infectious aerosols (respiratory droplets). | [[Influenza virus]], Rhinovirus, [[Measles virus]], [[Varicella-zoster virus]] |
| **[[Right-Sided Heart Failure#Gastrointestinal Tract\|Gastrointestinal Tract]]** | Ingestion of contaminated food or water (Fecal-oral route). | [[Poliovirus]], [[Acute Diarrhoeal Diseases\|Rotavirus]], Hepatitis A virus, Hepatitis E virus |
| **Skin and Mucous Membranes** | • **Minor trauma:** Micro-abrasions. <br>• **Animal bite:** Inoculation of infected saliva.<br>• **Arthropod bite:** Blood-feeding insects (Vector-borne transmission). | • [[Human Papilloma Virus\|Human papillomavirus]] (HPV)<br>• [[Rabies virus]]<br>• [[Dengue virus]], Yellow fever virus |
| **Genitourinary Tract** | Direct sexual contact with infected secretions or mucosal surfaces. | [[Human immunodeficiency virus]] (HIV), Hepatitis B virus (HBV), Herpes simplex virus type 2 (HSV-2) |
| **Parenteral Route** | Direct introduction into the bloodstream via [[Cross Matching and Principles of Blood Transfusion\|blood transfusion]], contaminated needles, or intravenous drug abuse. | Hepatitis B virus (HBV), [[Hepatitis C\|Hepatitis C virus]] (HCV), Human immunodeficiency virus (HIV) |
| **Vertical Transmission** | Transmission from mother to fetus/neonate (transplacental, during delivery, or breast milk). | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV), [[Rubella virus]], Human immunodeficiency virus (HIV) |

*Mnemonic for common vertically transmitted infections:* **TORCH** 
(**T**oxoplasma, **O**ther agents, **R**ubella, **C**ytomegalovirus, **H**erpes simplex)

---

### Pathogenesis: Viral Dissemination and Spread

Following entry, the virus may remain localized to the primary site or spread systemically throughout the host's body.

*   **Primary Replication**: Multiplication of the virus at the initial portal of entry (e.g., respiratory or intestinal epithelium).
*   **Primary Viremia**: The virus invades the lymphatic system and spills over into the bloodstream, disseminating to distant sites.
*   **Secondary Site Replication**: The virus reaches and replicates within the reticuloendothelial system (such as the liver, [[spleen]], and bone marrow).
*   **Secondary Viremia**: A massive release of progeny virus from secondary sites back into the blood. This phase is typically associated with the onset of generalized symptoms and delivery to specific [[Allergy to Drugs#Target Organs|target organs]] (e.g., brain, skin).
*   **Neuronal Spread**: Certain viruses bypass the bloodstream entirely, traveling instead via retrograde transport along peripheral nerves to the [[central nervous system]] (e.g., Rabies virus).

---

### Virus-Host Interactions at the Cellular Level

Once a virus enters a host cell, the outcome of the infection depends on the nature of the virus and the permissiveness of the cell. The cellular responses to viral infection are broadly classified into the following types:

#### 1. Abortive Infection (Failed Infection)
*   **Mechanism**: The virus fails to replicate and produce infectious progeny.
*   **Causes**: The host cell is a nonpermissive cell (lacking essential enzymes, promoters, or transcription factors needed for replication), the infecting virus is a defective virus, or the host cell dies before the viral replication cycle is completed.

#### 2. Cytocidal Infection (Lytic Infection)
*   **Mechanism**: Viral replication is highly productive and results in direct [[cell death]].
*   **Pathology**: Death occurs due to the profound inhibition of host cellular DNA, RNA, and protein synthesis by specific viral genes.
*   **Examples**: [[Adenovirus]], Poliovirus.

#### 3. Persistent Infection (Productive but Non-cytocidal)
*   **Mechanism**: The host cell is permissive, and progeny virus is produced, but the host cell is not killed and continues its normal metabolic functions.
*   **Pathology**: Viruses are typically released continuously through budding at the [[plasma membrane]]. The host cell surface may be altered antigenically due to the insertion of viral glycoproteins.
*   **Examples**: Human immunodeficiency virus (HIV) in macrophages, Hepatitis B virus (HBV).

#### 4. Latent Infection
*   **Mechanism**: The viral genome persists inside the host cell indefinitely but does not actively replicate or produce progeny virions.
*   **Pathology**: The virus remains dormant (e.g., as an episome) but can be reactivated by triggers such as stress or immunosuppression to cause symptomatic disease.
*   **Examples**: [[Herpes simplex virus]] (latency in sensory ganglia), Varicella-zoster virus.

#### 5. Cell Transformation
*   **Mechanism**: The virus transforms normal host cells into malignant cells or tumor cells.
*   **Pathology**: Viral genes interfere with normal cellular growth regulation (e.g., via interaction with antioncoproteins like p53 or pRb), leading to uncontrolled cell division and immortalization.
*   **Examples**: Human papillomavirus (HPV), [[Epstein-Barr virus]] (EBV).

#### 6. Cytopathic Effect (CPE)
*   **Mechanism**: Visible morphological alterations in the host cell caused by viral infection.
*   **Presentations**:
    *   **Cell Rounding** and cell disintegration.
    *   **[[Pathogenesis of Viral Infections#Inclusion Bodies|Inclusion Bodies]]**: Intracellular aggregates of viral proteins/virions (e.g., Negri bodies in Rabies, Owl-eye inclusions in CMV).
    *   **Syncytium Formation**: Viral fusion proteins cause adjacent host cell membranes to merge, forming large multinucleated giant cells (e.g., Measles virus, [[Respiratory syncytial virus]]).

> [!warning] Diagram Alert
> Flowchart illustrating the different types of virus-host interactions at the cellular level, branching into Abortive, Cytocidal, Persistent, Latent, and Transforming infections.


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
---
