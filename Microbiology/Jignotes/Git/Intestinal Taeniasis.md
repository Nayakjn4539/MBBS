---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 520
---

# Intestinal Taeniasis

### Etiological Agents
Intestinal taeniasis in humans is primarily caused by two major species of cyclophyllidean cestodes (tapeworms), with a third subspecies identified more recently:
*   **[[Taenia saginata]]**: Commonly known as the beef tapeworm.
*   **[[Taenia solium]]**: Commonly known as the pork tapeworm.
*   **Taenia saginata asiatica**: Commonly known as the Asian tapeworm.

### Habitat and Hosts
*   **Definitive Host**: Man (harbors the adult worm).
*   **Intermediate Host**: 
    *   Cattle for *T. saginata*.
    *   Pig for *T. solium* and *T. saginata asiatica*.
*   **Habitat in Humans**: Adult worms reside in the small intestine, specifically the jejunum and ileum.

### Transmission and Life Cycle
> [!warning] Diagram Alert
> Life cycle of Taenia species showing transmission from intermediate hosts (cattle/pigs) to definitive host (man) via ingestion of cysts, and shedding of eggs in human feces

*   **Infective Form**: The larval stage inside the muscle tissue of the intermediate host.
    *   Cysticercus bovis (in cattle).
    *   Cysticercus cellulosae (in pigs).
*   **Diagnostic Form**: [[Fasciola Hepatica#Eggs|Eggs]] or gravid proglottids passed in human feces.
*   **Mode of Transmission**: Humans acquire the infection through the ingestion of raw or undercooked beef or pork containing the encysted larvae. 
*   *Note on Cysticercosis:* While ingestion of larvae causes intestinal taeniasis, ingestion of *T. solium* **eggs** directly by a human leads to [[cysticercosis]] (where man acts as the intermediate host). 

### Clinical Features
*   **Majority of cases**: Asymptomatic.
*   **Symptomatic cases**: Patients may present with mild [[Chronic abdominal pain|abdominal pain]], indigestion, anorexia, or [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
*   **Psychological distress**: Active crawling of gravid proglottids out of the anus (especially in *T. saginata*) causes severe distress and pruritus ani.

### Morphological and Biological Differences

| Feature | Taenia saginata | Taenia solium |
| :--- | :--- | :--- |
| **Common Name** | Beef tapeworm | Pork tapeworm |
| **Length** | 5–10 meters | 2–3 meters |
| **Scolex (Head)** | Large, quadrate | Small, globular |
| **Rostellum and Hooks** | Absent (Unarmed) | Present, armed with 2 rows of hooklets |
| **Suckers** | 4, frequently pigmented | 4, not pigmented |
| **Proglottids (Segments)** | 1000–2000 | 800–1000 |
| **Lateral Uterine Branches** | 15–30 on each side | 7–13 on each side |
| **Testes Follicles** | 300–400 follicles | 150–200 follicles |
| **Vaginal Sphincter** | Present | Absent |
| **Expulsion of Segments** | Expelled singly | Expelled in chains of 5–6 segments |
| **Eggs per Gravid Segment** | 80,000 eggs | 40,000 eggs |
| **Acid-Fastness of Egg** | Acid-fast | Non-acid-fast |

> **Mnemonic for distinguishing Taenia species:**
> **SAG**inata: **S**mooth (unarmed scolex), **A**cid-fast eggs, **G**iant (longer worm, more proglottids, more uterine branches).
> **SOL**ium: **S**piky (armed scolex), **O**nly few uterine branches (7-13), **L**eaves in chains (segments expelled together).

### Laboratory Diagnosis
*   **[[Viral Gastroenteritis#Stool Examination|Stool examination]]**: Microscopic detection of characteristic eggs or macroscopic identification of proglottids.
    *   *Note*: The eggs of both species are morphologically similar under routine light microscopy (thick, radially striated embryophore containing an oncosphere with 6 hooklets).
*   **Species Differentiation**: 
    *   **Acid-fast staining**: Taenia saginata eggs are acid-fast, whereas Taenia solium eggs are non-acid-fast.
    *   **Proglottid morphology**: Pressing a gravid segment between two glass slides and counting the lateral branches of the [[uterus]] (15–30 for *T. saginata* vs. 7–13 for *T. solium*).
*   **Cellophane tape method**: Can be utilized to recover eggs from the perianal folds, particularly useful for *T. saginata* which actively crawls out of the anus.

### Treatment
*   **Drug of Choice**: [[Praziquantel]] (single dose of 5–10 mg/kg is highly effective).
*   **Alternative Agents**: [[Niclosamide]] (2 g single dose) or [[Albendazole]].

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
