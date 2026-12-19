---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 201
---

### **Erythema Infectiosum**

Erythema infectiosum, commonly referred to as slapped-cheek disease, is a self-limiting viral exanthem primarily affecting children. 

#### **Etiology**
*   **Pathogen:** It is caused by [[Parvovirus infection|parvovirus B19]].
*   **Epidemiology:** Often presents as an outbreak of illness in local primary schools.

#### **Clinical Features**
The disease progresses through characteristic clinical stages:
*   **Prodrome:** The illness typically begins with a [[fever]] and generalized malaise.
*   **Facial Rash:** Following the initial symptoms, children develop a bright red rash over their cheeks, classically termed the **slapped cheek appearance**. This is often accompanied by circumoral pallor (distinct pallor around the mouth). The facial rash typically settles within a few days.
*   **Body Rash:** A more generalized rash follows, which is classically described as a **lacy rash** or **reticulated rash** with central clearing. This rash can fluctuate in intensity and may persist for a week or more.
*   **Musculoskeletal Signs:** A few days following the rash, some children may develop joint involvement, presenting as [[arthritis]] or arthralgia.

> [!warning] Diagram Alert
> Illustration showing the clinical progression of Erythema Infectiosum, highlighting the slapped cheek appearance followed by the descending lacy reticular rash on the trunk and extremities

#### **Complications and Special Associations**
While generally mild in healthy children, parvovirus B19 infection can cause severe, life-threatening complications in specific patient populations. 

| **Patient Population** | **Clinical Complication** | **Pathophysiological Effect** |
| :--- | :--- | :--- |
| **Patients with Hemolytic Anemias** (e.g., sickle-cell anaemia) | **Aplastic crisis** | The virus targets erythroid precursors, leading to a sudden, severe halt in red blood cell production, culminating in a severe aplastic crisis. |
| **Pregnant Women** | **Intrauterine transmission** | Infection during pregnancy can cross the placenta. This leads to severe fetal anemia, [[myocarditis]], and **non-immune hydrops fetalis** (severe fetal edema), which may result in fetal death. |

#### **Mnemonic**
To remember the key features of Erythema Infectiosum (Parvovirus B19), use the mnemonic **SLAP**:
*   **S**ickle cell complication (aplastic crisis)
*   **L**acy, reticulated body rash
*   **A**rthritis and arthralgia
*   **P**regnancy complication (hydrops fetalis due to severe fetal anemia)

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
