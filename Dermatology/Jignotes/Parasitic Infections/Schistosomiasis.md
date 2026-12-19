---
status: pending
tags: []
subject: Dermatology
topic: Parasitic Infections
up: 95
---

# Schistosomiasis

**Overview and Pathogenesis**
Schistosomiasis is a parasitic infection that begins when an individual swims or wades in polluted streams containing infectious cercariae. 
*   **Transmission**: The cercariae penetrate the skin and enter the bloodstream.
*   **Target Organs**: The parasites migrate to and inhabit the [[Duplex doppler ultrasound#Venous System|venous system]] draining specific organs based on the species:
    *   *[[Schistosoma haematobium]]*: Inhabits the venous system of the [[urinary bladder]].
    *   *[[Schistosoma mansoni]]* and *[[Schistosoma japonicum]]*: Inhabit the venous system of the intestines.
*   **Immunological Response**: The host mounts a moderate Th1 response to parasite antigens, accompanied by a strong Th2 response that is primarily responsible for propagating fibrogenesis within the liver.

**Clinical Features**
The clinical progression of schistosomiasis is characterized by localized and systemic dermatological and medical signs spanning three main phases:

#### 1. Early Cutaneous Stage (Swimmer's Itch)
*   **Onset**: Occurs shortly after cercariae penetrate the skin.
*   **Presentation**: Characterized by mild itching and a papular dermatitis, typically found on the feet and other exposed parts of the body.

#### 2. Acute Systemic Stage (Katayama Fever)
*   **Onset**: Follows an asymptomatic [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]]. Katayama fever (or urticarial fever) typically occurs 4 to 8 weeks after infection, which coincides with the onset of oviposition (egg-laying).
*   **Epidemiology**: Most frequently seen with *Schistosoma japonicum* infections, endemic to China, Japan, and the Philippines.
*   **Presentation**: Acts as a serum sickness-like reaction. Symptoms include:
    *   Sudden illness with [[fever]] and chills
    *   [[Urticaria]] and petechial hemorrhages
    *   Pneumonitis
    *   [[Pulmonary Eosinophilia|Eosinophilia]]
    *   Abdominal cramps
    *   [[Arthritis]]
    *   Liver involvement and spleen involvement

#### 3. Chronic Cutaneous Stage (Bilharziomas)
*   **Etiology**: Triggered by deposited eggs of *Schistosoma haematobium* or *Schistosoma mansoni*.
*   **Sites of Predilection**: Typically involves the genitalia, [[perineum]], and buttocks.
*   **Morphology**:
    *   Soft, vegetating, cauliflower-shaped masses and extensive hard masses.
    *   Riddled with fistulous tracts and sinuses that exude a seropurulent discharge with a highly characteristic odor.
    *   Development of phagedenic ulcerations.
    *   Pseudoelephantiasis of the scrotum, penis, or labia.
*   **Ectopic/Extragenital Lesions**: Infrequently, a papular eruption can occur on the trunk. These lesions tend to group into darkly pigmented, scaly plaques.
*   **Complications**: Over time, these chronic lesions have the potential to undergo malignant changes.

**Histopathology and Parasitology**
*   **Microscopic Findings**: Skin biopsy reveals bilharzial ova undergoing degeneration and calcification.
*   **Cellular Infiltrate**: The surrounding area exhibits a cellular reaction composed of histiocytes, [[Neutrophil Structure and Function|eosinophils]], and occasional giant cells.
*   **Identification of Species**: The ova of *Schistosoma mansoni* are distinctly characterized by a thick chitinous wall and a prominent lateral spine.

> [!warning] Diagram Alert
> microscopic view of Schistosoma mansoni ova highlighting the thick chitinous wall and lateral spine

**Comparative Features of Schistosoma Species**

| Schistosoma Species | Primary Target | Key Associated Clinical Features | Diagnostic Findings |
| :--- | :--- | :--- | :--- |
| *Schistosoma haematobium* | Urinary bladder | Bilharziomas, pseudoelephantiasis | Degenerating bilharzial ova |
| *Schistosoma mansoni* | Intestines | Bilharziomas, liver fibrogenesis | Ova with thick chitinous wall & lateral spine |
| *Schistosoma japonicum* | Intestines | Katayama fever (urticaria, arthritis, fever) | Strongly associated with oviposition |

**Mnemonic to Remember Schistosoma Species:**
**M.H.J.** (Major Health Jokers)
*   **M**ansoni = **M**asses (Bilharziomas) & **M**esenteric (Intestines)
*   **H**aematobium = **H**abitat is Bladder
*   **J**aponicum = **J**apan/Asia & **J**oint pain (Katayama fever/Arthritis)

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
