---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 273
---
# Antigen Detection tests of Parasites

### Antigen Detection Tests in Parasitology

[[Streptococcus pyogenes#Antigen Detection|Antigen detection]] methods are pivotal in modern diagnostic parasitology. They identify specific parasitic antigens in clinical specimens (such as [[blood]], stool, urine, or [[cerebrospinal fluid]]). These tests are highly valuable because they confirm an active infection, can be used to monitor response to treatment, and bypass the limitations of traditional [[Carcinoma of Oral Cavity and Tongue#Microscopy|microscopy]] (which relies heavily on observer expertise and requires a high parasitic load).

#### Advantages of Antigen Detection
*   **Differentiates active from past infection:** Unlike antibody detection, antigens disappear rapidly after successful treatment.
*   **Independent of morphological integrity:** Detects parasites even if they are destroyed during sample transport or processing.
*   **Monitoring treatment:** Decreasing antigen titers indicate successful therapy.
*   **Ease of use:** Formats like Rapid diagnostic tests (RDTs) and Immunochromatographic tests (ICT) can be performed rapidly in field settings without specialized equipment.

---

### Intestinal Parasites (Copro-antigen Detection)

Detection of coproantigen (parasite antigen excreted in feces) is widely used for gastrointestinal pathogens, especially when trophozoites or cysts are scant or morphologically degraded.

*   **[[Entamoeba histolytica]]**:
    *   **Intestinal amoebiasis**: [[Enzyme-linked immunosorbent assay]] (ELISA) detects specific cyst wall protein antigens in stool with >95% sensitivity and specificity.
    *   **[[Amoebic liver abscess]] (ALA)**: The Lectin antigen is typically absent in stool but can be demonstrated in serum (up to 100% sensitive if tested early before treatment), liver pus (100% sensitive), and saliva (70% sensitive).
*   **[[Giardia lamblia]]**:
    *   ELISA and Direct fluorescent antibody (DFA) tests target cyst wall protein antigens in stool. Highly sensitive (90–100%) and specific (99–100%), overcoming the intermittent shedding of cysts.
*   **Cryptosporidium parvum**:
    *   ELISA formats detect *C. parvum*-specific coproantigen in stool (sensitivity ranging from 66% to 100%).

> **Mnemonic:** For the **Triage Parasite Panel** (a single multiplex ICT/ELISA test that simultaneously detects the three most important waterborne intestinal parasites), remember **"CAGE"**:
> **C** - **Cryptosporidium parvum**
> **A** - **[[Amoebiasis]]** (*Entamoeba histolytica*)
> **G** - **Giardia lamblia**
> **E** - **Enteric pathogens**

---

### Blood and Tissue Parasites

#### 1. Malaria (Plasmodium species)
Rapid diagnostic tests (RDTs) utilize immunochromatographic tests to detect specific malarial antigens in [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]].
*   **Histidine rich protein-2 (Pf-HRP-2)**: Exclusively produced by the trophozoites and young gametocytes of *[[Malaria|Plasmodium falciparum]]*. Remains positive for weeks after treatment; highly useful to diagnose malaria in pregnancy when parasites sequester in the placenta.
*   **Parasite lactate dehydrogenase (pLDH)**: Available as a pan-malarial antigen (detects all species) or as species-specific variants. It is produced only by living parasites, making it an excellent marker for **monitoring response to treatment**.
*   **Parasite aldolase**: A pan-malarial antigen produced by all *Plasmodium species*.

> [!warning] Diagram Alert
> diagram of a rapid diagnostic test (RDT) cassette for malaria showing the control line, pan-malarial test line (pLDH/Aldolase), and P. falciparum-specific test line (HRP-2)

#### 2. Lymphatic Filariasis ([[Wuchereria bancrofti]])
*   Detects circulating filarial antigens in blood using highly specific [[monoclonal antibodies]] (such as **Og4C3** and **AD12**).
*   **Clinical Value:** Highly sensitive (96–100%) and specific (95–100%). It can be performed on blood drawn during the **daytime**, bypassing the strict requirement for nocturnal blood collection needed for [[Brugia Malayi#Microfilariae|microfilariae]] microscopy. Can also be detected in urine.

#### 3. Neurocysticercosis ([[Taenia solium]])
*   ELISA using monoclonal antibodies detects *T. solium* antigens in cerebrospinal fluid (CSF) or serum.
*   **Clinical Value:** Correlates with the viable parasitic burden. Antigen levels disappear following successful anti-parasitic treatment, enabling its use for disease monitoring.

#### 4. Hemoflagellates
*   **[[Trypanosoma cruzi]]** (Chagas disease): Antigens can be detected in serum and urine via Chemiluminescent immunoassay (CLIA).
*   **[[Trypanosoma brucei]]** (African sleeping sickness): Antigen detection in serum and cerebrospinal fluid using ELISA.

---

### Trematodes (Flukes)

*   **Schistosoma species**:
    *   **Circulating cathodic antigen (CCA)**: Found in much higher concentrations in urine than in serum. Easily detected via dipstick assays.
    *   **Circulating anodic antigen (CAA)**: Detected primarily in serum.
    *   **Soluble egg antigen (SEA)**: Detected via ELISA using monoclonal antibodies (MAb-SEA) showing >90% sensitivity in serum and urine.
*   **[[Paragonimus westermani]]**:
    *   Antigen detection via Dot ELISA is useful, especially in extra-pulmonary cases where sputum microscopy is unhelpful.

---

### Summary Table of Target Antigens

| Parasitic Disease | Target Antigen Detected | Clinical Specimen |
| :--- | :--- | :--- |
| **Malaria** | Histidine rich protein-2 (HRP-2), Parasite lactate dehydrogenase (pLDH), Parasite aldolase | Blood |
| **[[Lymphatic filariasis]]** | Circulating filarial antigen (using Og4C3 & AD12 antibodies) | Blood, Urine |
| **[[Intestinal Amoebiasis]]** | Cyst wall protein | Stool |
| **Amoebic Liver Abscess** | Lectin antigen | Serum, Liver pus, Saliva |
| **[[Giardiasis]]** | Cyst wall protein | Stool |
| **[[Schistosomiasis]]** | Circulating cathodic antigen (CCA), Circulating anodic antigen (CAA) | Urine (CCA), Serum (CAA) |
| **[[Neurocysticercosis]]** | Taenia solium antigen | Cerebrospinal fluid, Serum |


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
