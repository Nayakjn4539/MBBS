---
status: pending
tags: []
subject: Pathology
topic: Obligate Intracellular Bacterial Infections
up: 294
---

# Ehrlichiosis

### Ehrlichiosis and Anaplasmosis

**Etiology and Transmission**
Both diseases are caused by Gram-negative, obligate intracellular bacteria that are transmitted to humans via tick vectors.
*   **Ehrlichiosis:** Caused primarily by *Ehrlichia chaffeensis*. It is transmitted by the lone star tick.
*   **Anaplasmosis:** Caused primarily by *Anaplasma phagocytophilum*. It is transmitted by the deer tick (which is also the vector for *Borrelia burgdorferi* and *Babesia*, making co-infections possible).

**Pathogenesis and Target Cells**
These organisms are well adapted to the intracellular environment. They avoid host defenses by entering and proliferating within the cytoplasm of specific white blood cells:
*   *Ehrlichia chaffeensis* predominantly infects **[[monocytes]]**.
*   *Anaplasma phagocytophilum* predominantly infects **[[Leukocyte Classification#Neutrophils|neutrophils]]**.

*Mnemonic:* Remember the specific target cells using the acronym **MEGA**:
*   **M**onocytic = **E**hrlichiosis
*   **G**ranulocytic = **A**naplasmosis

**Clinical Features**
The clinical presentation for both infections is very similar, often beginning as a nonspecific but severe illness. 
*   **Classic Presentation:** Characterized by the abrupt onset of [[fever]], headache, and malaise.
*   **Dermatologic Findings:** A rash is generally nonspecific (macular, maculopapular, or petechial) and occurs in approximately 40% of people specifically infected with *Ehrlichia chaffeensis*.
*   **Complications:** Without prompt recognition, the disease may progress to severe and life-threatening systemic involvement, including respiratory insufficiency, [[Acute renal failure|renal failure]], and [[shock]].

**Morphology and Laboratory Diagnosis**
*   **Microscopy:** The diagnostic hallmark on peripheral blood smears is the presence of **morulae** within the cytoplasm of affected [[Functions of Blood|leukocytes]]. Morulae are characteristic cytoplasmic inclusions composed of masses of bacteria that occasionally take the shape of a mulberry. 
*   **Confirmatory Testing:** While morulae are a key morphological finding, the diagnosis is usually made clinically and confirmed through **serology** or **immunostaining** of the organisms.

> [!warning] Diagram Alert
> peripheral blood smear highlighting a monocyte or neutrophil containing a basophilic mulberry shaped cytoplasmic inclusion representing a morula

**Summary of Key Differences**

| Feature | Ehrlichiosis | Anaplasmosis |
| :--- | :--- | :--- |
| **Causative Agent** | *Ehrlichia chaffeensis* | *Anaplasma phagocytophilum* |
| **Arthropod Vector** | Lone star tick | Deer tick |
| **Primary Target Cell** | Monocytes | Neutrophils |
| **Microscopic Finding** | Morulae | Morulae |
| **Rash Frequency** | Occurs in ~40% of patients | Rare / Nonspecific |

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
