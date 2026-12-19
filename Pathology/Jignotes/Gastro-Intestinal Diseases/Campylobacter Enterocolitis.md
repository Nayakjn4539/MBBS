---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 597
---

# Campylobacter Enterocolitis

*(Note: To provide a comprehensive and exam-ready response, certain detailed microbiological and clinical features included below are derived from external medical knowledge. You may want to independently verify that information, although the core pathological findings and diagnostic methods are directly supported by the provided text.)*

#### Aetiopathogenesis
*   **Causative Organism**: Campylobacter species (most commonly *[[Campylobacter jejuni]]*) are a well-known cause of inflammatory gastroenteritis.
*   **Microbiology** *(External Knowledge)*: It is a curved, comma-shaped or "seagull-shaped" Gram-negative bacillus that is microaerophilic and grows best at warm temperatures (42°C).
*   **Transmission** *(External Knowledge)*: Infection typically occurs via the fecal-oral route, primarily through the ingestion of undercooked poultry, unpasteurized milk, or contaminated water.

#### Pathologic Features and Morphology
*   **Site of Involvement**: The organism produces an ulceroinflammatory disease that characteristically affects both the small intestine and the large intestine.
*   **Macroscopic/Gross Features**: The pathogen induces mucosal damage leading to the formation of ulcers throughout the affected bowel segments. 
*   **Microscopic Features**:
    *   The intestinal mucosa demonstrates acute inflammatory infiltrates, crypt abscesses, and mucosal ulceration *(External Knowledge)*.
    *   **Staining**: The bacteria can be identified in tissue sections or cytological smears utilizing the Giemsa stain.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of campylobacter enterocolitis, illustrating ingestion of contaminated food, bacterial survival in gastric acid, mucosal invasion in the small and large intestine, and subsequent ulcer formation

#### Laboratory Diagnosis
*   **Culture**: Isolation of the organism via stool culture is the definitive method for diagnosis. 
*   **Clinical Alert**: A stool culture returning positive for *Campylobacter* is considered a critical value in the laboratory, requiring the immediate attention of the treating clinician.
*   **Stool Microscopy**: Due to the invasive nature of the disease, stool samples often test positive for occult blood and show abundant white blood cells (leukocytes) *(External Knowledge)*.

#### Complications *(External Knowledge)*
While the inflammatory gastroenteritis is usually self-limiting, severe post-infectious autoimmune complications can arise weeks later:
*   **[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]]**: An acute demyelinating polyneuropathy caused by molecular mimicry between the bacterial lipooligosaccharide and human peripheral nerve gangliosides.
*   **[[Reactive arthritis]]**: An autoimmune cross-reactive response affecting the joints (formerly known as Reiter's syndrome).

#### Mnemonic
Use the word **"CAMP"** to remember the key testing and pathology facts for Campylobacter:
*   **C** - **C**ritical value when isolated in a stool culture.
*   **A** - **A**ffects both the small and large intestines, leading to mucosal ulcers.
*   **M** - **M**icroscopic identification is aided by the Giemsa stain.
*   **P** - **P**roduces an inflammatory gastroenteritis.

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
