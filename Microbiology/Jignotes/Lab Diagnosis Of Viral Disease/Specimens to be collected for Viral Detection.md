---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 177
---

# Specimens to be collected for Viral Detection

### General Principles of Viral Specimen Collection

The accurate laboratory diagnosis of a viral infection heavily relies on the quality, timing, and appropriate transport of the collected clinical specimen.

*   **Timing of Collection**: Specimens must be collected as early as possible during the **acute phase** of the illness (usually within the first 3 to 7 days after symptom onset), because viral shedding is at its peak and rapidly decreases as the immune response develops.
*   **Choice of Swabs**: Always use **synthetic swabs** (e.g., Dacron swabs, Rayon swabs, or polyester swabs). 
    *   *Avoid* cotton swabs (contain fatty acids) and calcium alginate swabs, as these materials are toxic to many viruses and can inhibit [[Hepatitis B#Viral Replication|viral replication]] in tissue culture.
*   **Transport Media**: Specimens should be immediately placed in a **Viral Transport Medium** (**VTM**) to prevent drying and maintain viral viability. VTM typically contains balanced salt solution, [[Protein|proteins]] (like fetal calf serum), and antibiotics/antifungals to inhibit the overgrowth of commensal bacteria and fungi.
*   **Storage and Temperature**: 
    *   Most viruses are highly heat-labile. Specimens must be transported immediately on ice (maintained at **4°C**).
    *   If a delay of more than 4 days is expected, specimens should be frozen at **-70°C**.
    *   *Never* store viral specimens at standard freezer temperatures (**-20°C**), as the formation of ice crystals at this temperature destroys the [[HIV infection of T cell#Viral Envelope|viral envelope]] and virion structure.

---

### Specimens by Clinical Syndrome and Target Organ

The choice of specimen is directly dictated by the pathogenesis of the virus, its portal of entry, and the specific [[Allergy to Drugs#Target Organs|target organs]] it infects.

| Clinical Syndrome | Suspected Viral Pathogens | Preferred Clinical Specimens |
| :--- | :--- | :--- |
| **Respiratory Tract Infections** | [[Influenza virus]], [[Respiratory syncytial virus]] (RSV), Rhinovirus, [[Adenovirus]], Coronavirus | Nasopharyngeal swab, throat swab, nasal aspirate, bronchoalveolar lavage (BAL), sputum |
| **Central Nervous System Infections** | [[Enteroviruses]], [[Herpes simplex virus]] ([[HSV Infection\|HSV]]), [[Rabies virus]], [[Arboviruses]], [[Mumps virus]] | [[Cerebrospinal fluid]] ([[Organization Of Nervous System\|CSF]]), brain biopsy (post-mortem) |
| **Gastrointestinal Infections** | [[Acute Diarrhoeal Diseases\|Rotavirus]], Norovirus, Astrovirus, Enteric Adenovirus | Stool specimen, rectal swab, vomitus |
| **[[Vitamin A#Cutaneous Lesions\|Cutaneous Lesions]] / Vesicular Rashes** | [[Varicella-zoster virus]] (VZV), HSV, [[Measles virus]], [[Rubella virus]], [[Poxviruses]] | Vesicular fluid, lesion scraping (for [[Tzanck smear]]), skin biopsy |
| **Bloodstream Infections / Viremia** | [[Human immunodeficiency virus]] ([[HIV  AIDS\|HIV]]), Hepatitis viruses (A, B, C, D, E), [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] ([[Cytomegalovirus\|CMV]]), [[Epstein-Barr virus]] ([[Epstein-Barr Virus\|EBV]]), [[Dengue virus]] | Whole blood, serum, plasma, [[buffy coat]] |
| **Genitourinary Infections** | [[Human Papilloma Virus\|Human papillomavirus]] (HPV), HSV-2 | Endocervical swab, vaginal swab, urethral discharge, genital ulcer scraping |
| **Ocular Infections** | Adenovirus (causing epidemic keratoconjunctivitis), HSV-1 | Conjunctival swab, corneal scraping, tears |

---

### Pathogen-Specific Specimen Highlights

Certain viral pathogens require highly specific sampling techniques based on their unique tissue tropism:

*   **Rabies virus**: The virus travels via neural pathways and spreads centrifugally. Ideal ante-mortem specimens include **hair follicles** taken from the **nape of the neck**, **corneal impression smears**, and **saliva**. Post-mortem diagnosis relies on a brain biopsy (specifically from the [[hippocampus]] or [[cerebellum]]) to detect **Negri bodies**.
*   **Mumps virus**: Has a high affinity for glandular epithelium. The ideal specimen is a **buccal swab** or **oral swab** collected after gently massaging the parotid gland for 30 seconds. Virus is also heavily shed in urine, saliva, and [[seminal fluid]].
*   **Measles virus**: Best recovered from a **nasopharyngeal swab**, conjunctival swab, or urine.
*   **Cytomegalovirus (CMV)**: For congenital infections, **urine** and **saliva** are high-yield. In immunocompromised patients, bronchoalveolar lavage or [[blood]] (for detecting pp65 antigen in the buffy coat) is utilized.

> [!warning] Diagram Alert
> Flowchart illustrating a human body map with arrows pointing to various anatomical sites (e.g., nose, skin, GI tract, CNS, blood) linked to the specific viral specimens to be collected from each site and the transport conditions required (4°C vs -70°C).

---

### Fun and Easy Mnemonics

**1. Mnemonic for Viral Specimen Handling Rules:**
Remember the acronym **"V-T-M"** for optimal viral collection:
*   **V** - **Viral Transport Medium** is always required!
*   **T** - **Timing** is everything (Collect early in the acute phase!).
*   **M** - **Maintain** at **4°C** (Ice) or freeze at **-70°C**. *Never -20°C!*

**2. Mnemonic for Swab Selection:**
**"Cotton is Rotten, Synthetics are Splendid!"**
*   Avoid cotton swabs (fatty acids kill viruses) and calcium alginate (toxic).
*   Always use synthetic swabs like Dacron, Rayon, or Polyester.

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
