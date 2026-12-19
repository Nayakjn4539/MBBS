---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 59
---

# Brucellosis

Brucellosis is a bacterial infection also known as undulant fever. It is caused by Brucellae, which are gram-negative rods that can produce either an acute febrile illness with headache or an indolent chronic disease. 

### Etiology and Transmission
*   **Pathogen:** Brucellae (gram-negative rods).
*   **Transmission Route:** The infection is acquired primarily by contact with infected animals or animal products. It can also be contracted by consuming contaminated food sources, such as unpasteurized milk or cheese.

### Risk Factors and High-Risk Groups
Certain occupations and behaviors significantly increase the risk of exposure to Brucellae.
*   Workers in the meatpacking industry (highest risk).
*   Veterinarians.
*   Pet owners.
*   Travelers who consume unpasteurized milk or cheese.

> [!warning] Diagram Alert
> flowchart showing the transmission cycle of brucellosis from animal reservoirs and unpasteurized dairy products to human occupational and dietary exposure

### Systemic Clinical Features
The systemic presentation of Brucellosis can vary from an acute presentation to a chronic, indolent state:
*   **Acute phase:** Presents as an acute febrile illness accompanied by a severe headache.
*   **Chronic phase:** Characterized by an indolent chronic disease featuring weakness, malaise, and a low-grade fever.

### Cutaneous Manifestations
Approximately 5–10% of patients with Brucellosis will develop skin lesions. The dermatological findings are highly variable and protean in nature. 

The reported [[Toxic Epidermal Necrolysis#Cutaneous Manifestations|cutaneous manifestations]] include:
1.  Erythematous papules
2.  Diffuse erythema
3.  [[Abscesses]]
4.  Erysipelas-like lesions
5.  [[Leukocytoclastic vasculitis]]
6.  Thrombocytopenic purpura
7.  [[Stevens-Johnson syndrome]]
8.  Erythema nodosum-like lesions

### Histopathology
When a biopsy of a cutaneous lesion is performed, the histological examination may reveal the presence of noncaseating granulomas.

### Summary Table: Brucellosis Characteristics

| Category | Key Features |
| :--- | :--- |
| **Organism** | Brucellae (gram-negative rods) |
| **Synonym** | Undulant fever |
| **Vector/Source** | Infected animals, animal products, unpasteurized milk |
| **Systemic Symptoms** | Low-grade fever, headache, weakness, malaise |
| **Skin Lesions** | Seen in 5–10% of patients (e.g., abscesses, erysipelas-like lesions, leukocytoclastic vasculitis) |
| **Histology** | Noncaseating granulomas |

### Mnemonic for Brucellosis
To easily remember the key high-yield exam points for Brucellosis, use the mnemonic **BRUCELLA**:
*   **B** - **B**ugs: Brucellae (gram-negative rods)
*   **R** - **R**isk groups: Veterinarians, meatpacking industry workers
*   **U** - **U**ndulant fever / **U**npasteurized milk
*   **C** - **C**hronic indolent disease (with weakness and malaise)
*   **E** - **E**rythema nodosum-like and **E**rysipelas-like lesions
*   **L** - **L**eukocytoclastic vasculitis
*   **L** - **L**ow-grade fever
*   **A** - **A**bscesses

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
