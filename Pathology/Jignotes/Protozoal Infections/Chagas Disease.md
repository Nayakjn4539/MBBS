---
status: pending
tags: []
subject: Pathology
topic: Protozoal Infections
up: 306
---


# Chagas Disease (American Trypanosomiasis)

Chagas disease is an infectious disease caused by the kinetoplastid, intracellular protozoan parasite *[[Trypanosoma cruzi]]*. It is a major public health issue in South America (particularly Brazil) and Mexico, with an estimated 8 million people infected globally. 

### Etiology and Vector
*   **Pathogen:** *Trypanosoma cruzi* 
*   **Vector:** Triatomine bugs (commonly known as kissing bugs or reduviids). These insects typically hide in the cracks of loosely constructed dwellings, feed on sleeping inhabitants, and excrete the parasites in their feces.

### Modes of Transmission
Transmission of *Trypanosoma cruzi* can occur through several established routes:

| Route of Transmission | Mechanism |
| :--- | :--- |
| **Vector-borne** | Feces of infected Triatomine bugs are rubbed into the bite wound or intact mucous membranes by the host during scratching. |
| **Oral Ingestion** | Consumption of food or beverages contaminated with the bugs and/or their feces. |
| **Iatrogenic** | Receipt of infected blood products or via [[organ transplantation]]. |
| **Vertical** | Congenital transmission from an infected mother to the fetus. |

> [!warning] Diagram Alert
> flowchart showing the life cycle and transmission pathways of trypanosoma cruzi from the triatomine bug to the human host

### Pathogenesis and Cellular Invasion
The infective process of *Trypanosoma cruzi* involves a highly specialized mechanism to invade and survive within host cells, specifically targeting [[macrophages]], as well as smooth muscle, skeletal muscle, and heart muscle.

1. **Host Cell Adhesion:** *Trypanosoma cruzi* possesses a superfamily of glycosylphosphatidylinositol-anchored surface glycoproteins that interact with host extracellular matrix proteins (like laminin, fibronectin, [[Alveolar-Capillary Membrane|collagen]]) to mediate adhesion and invasion.
2. **Intracellular Entry:** The parasite enters the host cell and requires brief exposure to the acidic environment of the phagolysosome to develop into its intracellular stage.
3. **Phagosome-Lysosome Fusion:** The invading trypomastigotes elevate cytoplasmic calcium concentrations in the host cell, actively promoting the fusion of the phagosome with the lysosome.
4. **Cytoplasmic Escape:** The low pH of the lysosome activates pore-forming proteins from the parasite, which disrupt the lysosomal membrane and release the parasite into the host cell [[cytoplasm]].
5. **Replication and Release:** In the cytoplasm, the parasites transform into rounded amastigotes and multiply. They eventually develop flagella, lyse the host cell, enter the bloodstream, and disseminate to target tissues.
6. **Immune Evasion:** The parasite successfully evades host immune defenses by expressing complement regulatory proteins that inhibit [[complement system]] activation.

### Clinical and Morphological Features

**Acute Phase**
*   **Cutaneous Lesion:** The site of skin entry may present as a transient, erythematous nodule.
*   **Acute Myocarditis:** Can be life-threatening; approximately 10% of patients die during acute attacks due to severe myocardial injury.

**Chronic Phase**
*   **Chronic Myocarditis:** Surviving patients often develop chronic immune-mediated [[myocarditis]].
*   **Cardiac Insufficiency:** Progressive damage leads to cardiac failure over a span of 10 to 20 years.
*   **Smooth Muscle Damage:** The parasite penetrates and damages smooth muscle, which can lead to dysfunction in other organs (e.g., gastrointestinal tract).

### Histopathology
Microscopic examination of affected tissues, particularly the myocardium, reveals distinct diagnostic features:
*   **Parasitized Cells:** Scattered myofibers distended with intracellular trypanosomes (amastigote forms).
*   **Myofiber Necrosis:** Individual muscle cell necrosis is frequently observed.
*   **Inflammatory Infiltrate:** A mixed inflammatory response surrounding the parasitized cells, composed of [[Leukocyte Classification#Neutrophils|neutrophils]], [[lymphocytes]], macrophages, and occasional [[Neutrophil Structure and Function|eosinophils]].

### Laboratory Diagnosis
*   **Acute Disease:** Diagnosis is typically made by demonstrating the circulating parasites on a [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]].
*   **Chronic Disease:** Due to low parasitemia in later stages, serology is the most common and reliable method for diagnosing chronic infections.

---
**Mnemonic for Chagas Disease:**
**C** - **C**ruzi (*Trypanosoma cruzi*)
**H** - **H**eart issues (Acute & Chronic Myocarditis)
**A** - **A**mericas (Endemic in South America/Mexico)
**G** - **G**I and Muscle involvement (Penetrates smooth muscle)
**A** - **A**mastigotes (Intracellular replicating form)
**S** - **S**mear (Acute) / **S**erology (Chronic) for diagnosis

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
