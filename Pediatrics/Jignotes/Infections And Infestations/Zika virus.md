---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 215
---

# Zika virus

### Zika Virus Infection

**Etiology and Transmission**
*   **Agent**: Zika virus is an emerging infectious pathogen classified under arboviral infections.
*   **Vector**: It is transmitted primarily through the bite of the infected **[[Community Medicine/Jignotes/COMMUNICABLE DISEASES/Aedes aegypti index|Aedes mosquito]]**.
*   **Incubation Period**: The disease has a short [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] of less than 10 days, similar to other arboviruses like [[dengue]] and [[yellow fever]].

**Congenital Zika Syndrome**
The most clinically significant manifestation in the pediatric age group arises from intrauterine transmission, leading to **Congenital Zika syndrome**. The major clinical features in an affected neonate include:

*   **Microcephaly**: A hallmark neurological consequence resulting in an abnormally small head and brain maldevelopment.
*   **Visual defects**: Ocular involvement typically presents as **macular scars**, leading to impaired vision.
*   **Arthrogryposis congenita**: Affected infants are born with multiple joint contractures and severe **limb deformities**.
*   **Congenital Clubfoot**: Congenital Talipes Equinovarus, commonly referred to as **Congenital Clubfoot**, is frequently associated.
*   **Clinical Appearance**: Neonates infected with the Zika virus may present with a generalized **toxic appearance** at birth. 

> [!warning] Diagram Alert
> Flowchart or illustration depicting the triad/tetrad of Congenital Zika Syndrome featuring microcephaly, ocular macular scars, arthrogryposis, and CTEV in a newborn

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
