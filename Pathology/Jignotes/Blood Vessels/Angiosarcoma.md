---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 388
---

# Angiosarcoma

## Definition
**Angiosarcoma** is a rare, highly malignant and aggressive neoplasm arising from the malignant proliferation of **[[Mechanisms maintining Fluidity of Blood|endothelial cells]]** lining blood vessels. 

## Common Sites of Involvement
While it can occur anywhere in the body, the most commonly affected sites include:
*   **Skin** (most common site)
*   **Liver**
*   **Breast**
*   **Heart** (particularly the **right ventricle**)

## Risk Factors and Etiology
Hepatic angiosarcomas have a strong association with specific environmental, chemical, and occupational exposures. 

*Mnemonic to remember liver angiosarcoma risk factors:* **PAT**
*   **P**olyvinyl chloride (**PVC**) - occupational exposure in plastic manufacturing.
*   **A**rsenic - exposure through contaminated water or agricultural pesticides.
*   **T**horotrast - a radioactive contrast agent used historically in radiology.

## Morphological Features

### Gross Appearance
*   **Early lesions:** Cutaneous angiosarcomas can begin as multiple, deceptively small, and asymptomatic red papules or nodules that may be mistaken for benign vascular lesions.
*   **Advanced lesions:** They develop into large, fleshy masses of red-tan to gray-white tissue.
*   **Infiltrative borders:** The margins are poorly defined and blur imperceptibly into the surrounding normal structures.
*   Extensive **[[haemorrhage]]** and **[[Tissue Necrosis|necrosis]]** are characteristic gross findings.

### Microscopic Features
> [!warning] Diagram Alert
> Photomicrograph showing plump, atypical endothelial cells forming irregular vascular channels with areas of hemorrhage, solid cellular proliferation, and marked nuclear atypia
*   The histologic appearance varies depending on the degree of differentiation:
    *   **Well to moderately differentiated:** Plump, atypical, and pleomorphic **endothelial cells** that line distinct but irregular and anastomosing **vascular channels** or lumens. 
    *   **Poorly differentiated (anaplastic):** Wildly undifferentiated, dense, solid sheets of highly cellular tissue with severe cytologic atypia, frequent mitoses, and lack of well-defined blood vessels.

## Immunohistochemistry (IHC) Markers
Because poorly differentiated angiosarcomas can closely resemble other anaplastic carcinomas or sarcomas, confirming the endothelial origin of the tumor cells is crucial. The tumor cells will stain positive for the following vascular/endothelial markers:
*   **CD31** (This is the most specific and sensitive marker)
*   **[[Platelets|von Willebrand factor]]** (vWF)
*   **CD34**
*   **Vascular Endothelial Growth Factor** (VEGF)
*   **Factor VIII-related antigen**

## Clinical Behavior
*   Highly malignant with a very aggressive clinical course.
*   Local invasion is rapid, and distant hematogenous metastasis occurs early.
*   The overall prognosis is extremely poor.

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
