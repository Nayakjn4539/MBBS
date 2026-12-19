---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 536
---

# Amoebic Liver Abscess

### Etiology and Pathogenesis

Amoebic liver abscess (ALA) is a severe complication of intestinal amoebiasis caused by the protozoan parasite [[Entamoeba histolytica]]. 

*   In a few cases, the [[Secondary Skin Lesions#Erosion|erosion]] and [[Tissue Necrosis|necrosis]] of the small intestine are so extensive that the trophozoites gain entrance into the radicals of the portal veins.
*   They are carried away to the liver where they multiply and cause an amoebic liver abscess.
*   The amoebic trophozoites occlude the hepatic venules, which leads to anoxic necrosis of the [[Bilirubin Metabolism|hepatocytes]].
*   An inflammatory response surrounding the hepatocytes eventually leads to the formation of [[abscesses]].

### Pathology and Abscess Structure

Microscopically, the wall of an amoebic liver abscess is distinctly divided into three zones.

> [!warning] Diagram Alert
> structural zones of amoebic liver abscess showing inner necrotic zone middle degenerative zone and outer healthy zone with trophozoites

| Abscess Zone | Composition and Microscopic Findings |
| :--- | :--- |
| **Inner central zone** | Consists of necrotic hepatocytes completely lacking amoeba. |
| **Middle zone** | Comprised of degenerative hepatocytes, red blood cells (RBCs), a few leucocytes, and occasionally amoebic trophozoites. |
| **Outer zone** | Consists of healthy hepatocytes that are actively invaded with amoebic trophozoites. |

*Mnemonic to remember abscess zones and amoeba presence: **I N, M O, O I***
*   ***I**nner* = **N**o amoeba
*   ***M**iddle* = **O**ccasional amoeba
*   ***O**uter* = **I**nvaded by amoeba

### Characteristics of Aspirated Pus

The pus extracted from an amoebic liver abscess is highly characteristic and is classically described as **anchovy sauce pus**.
*   **Appearance:** Thick and chocolate brown in color.
*   **Chemical Nature:** The fluid is acidic, with a pH ranging from 5.2 to 6.7.
*   **Cellular Makeup:** It is comprised of necrotic hepatocytes without any true pus cells (neutrophils).
*   **Parasite Presence:** Occasional amoebic trophozoites are found mainly in the last few drops of the aspirated pus, because the amoebae multiply primarily in the wall of the abscess rather than the central fluid.

### Clinical Manifestations

Patients with an amoebic liver abscess typically present with the following signs and symptoms:
*   Tender [[Chronic Liver Disease|hepatomegaly]].
*   [[Fever]] accompanied by weight loss, [[Sweating Mechanism|sweating]], and weakness.
*   Rarely, [[jaundice]] may be seen.

**Complications:**
*   Hematogenous spread can occur from the liver affecting the brain, [[Anantomical development of lungs|lungs]], [[spleen]], and genitourinary organs.

### Laboratory Diagnosis

Diagnosing amoebic liver abscess requires a combination of clinical suspicion, imaging, and laboratory tests since stool microscopy is typically not useful for extraintestinal disease. 

*   **Microscopy:** Microscopic examination of liver pus can detect trophozoites (but never cysts) with less than 25% sensitivity; however, if found, it confirms the diagnosis.
*   **Culture:** Stool culture is considered a gold standard test but has very low sensitivity (<25%) for liver abscesses.
*   **Antigen Detection:** The lectin antigen is absent in stool but can be demonstrated in serum (70% sensitive in late stage, 100% sensitive when tested before treatment), liver pus (100% sensitive when tested before treatment), and saliva (70% sensitive).
*   **Antibody Detection:** Tests like [[enzyme-linked immunosorbent assay]] (ELISA), indirect hemagglutination (IHA), and indirect fluorescent antibody (IFA) can detect antibodies in the serum.
*   **Molecular Diagnosis:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) performed on amoebic liver pus approaches a sensitivity of 100% and a specificity of 90–100%.
*   **Histopathology:** In tissue sections using the periodic acid Schiff stain (PAS stain), the organism appears bright pink against a green-blue background.
*   **Imaging:** [[Ultrasonography]] (USG) of the liver reveals the site of the abscess and its extra-hepatic extension.
*   **Non-specific Findings:** Patients may present with Charcot Leyden crystals in stool and moderate leucocytosis in the blood.

### Treatment

*   **Primary Antimicrobial Therapy:** [[Metronidazole]] or [[tinidazole]] is the drug of choice for amoebic liver abscess. 
*   **Alternative/Adjunct Therapy:** Severe cases, including liver infections, may also be treated with [[chloroquine]] in combination with luminal agents. 
*   **Supportive Care:** Administration of fluid and electrolyte replacement alongside symptomatic treatment.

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
