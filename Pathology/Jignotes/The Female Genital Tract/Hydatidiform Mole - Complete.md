---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 832
---

# Hydatidiform Mole - Complete

### Pathogenesis and Genetics
*   A Complete Hydatidiform Mole is a benign abnormality of the chorionic epithelium (placenta) belonging to the spectrum of [[gestational trophoblastic disease]].
*   It arises from the fertilization of an empty ovum (an egg that has lost its maternal chromosomes).
*   The karyotype is strictly of paternal origin, resulting in a diploid genetic makeup.
*   In the majority of cases (90%), the karyotype is 46,XX, which occurs when a single 23,X sperm fertilizes an empty ovum and subsequently duplicates its genetic material.
*   Rarely, the karyotype is 46,XY, resulting from dispermy (two separate sperms fertilizing an empty ovum).
*   Because maternal genetic material is absent, [[Hyaluronic acid|embryogenesis]] cannot proceed normally, resulting in completely absent fetal parts.

### Clinical Features
*   **Presentation:** Patients classically present with vaginal bleeding and the passage of grape-like vesicles per vaginam.
*   **Uterine Size:** The [[uterus]] is characteristically "large for dates" (larger than expected for the gestational age).
*   **Hormonal Levels:** Serum human chorionic gonadotropin (hCG) levels are markedly elevated, much higher than in a normal pregnancy or a partial mole.

### Morphologic Features
> [!warning] Diagram Alert
> Macroscopic and microscopic features of a complete hydatidiform mole showing grape-like vesicles grossly and avascular, hydropic villi with diffuse trophoblastic proliferation under the microscope

**Gross Morphology:**
*   The uterine cavity is enlarged and characteristically filled with a mass of delicate, cystic, grape-like vesicles measuring up to 3 cm in diameter.
*   These vesicles contain clear, watery fluid.
*   There is a complete absence of embryonic tissue or fetal parts (though rarely a macerated fetus may be found in twin gestations).

**Microscopic Features:**
*   **Chorionic villi:** Most to all chorionic villi show marked, diffuse hydropic degeneration (swelling and oedema).
*   **Vascularity:** The swollen chorionic villi are characteristically avascular (fetal blood vessels are generally absent).
*   **Trophoblastic proliferation:** There is diffuse, circumferential proliferation of both the cytotrophoblast and the syncytiotrophoblast around the chorionic villi.
*   **Cellular atypia:** Diffuse and marked cytologic atypia is typically present in the proliferating trophoblast cells.

### Complications and Prognosis
*   About 20% of cases persist after initial therapy (evacuation) and may invade the myometrium to become an [[invasive mole]].
*   Approximately 2% to 3% of patients with a complete mole subsequently develop [[choriocarcinoma]], a highly malignant gestational trophoblastic tumour.
*   Despite the malignant potential, the overall survival rate approaches 100% with proper monitoring of hCG levels and [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] when indicated.

### Comparison: Complete vs. Partial Hydatidiform Mole

| Feature | Complete Mole | Partial Mole |
| :--- | :--- | :--- |
| **Karyotype** | 46,XX or 46,XY (Diploid, all paternal) | Triploid (69,XXY or 69,XXX) |
| **Fetal parts** | Absent | Present |
| **Uterine size** | Large for dates | Small for dates or normal |
| **Villous oedema** | Diffuse, all villi edematous | Patchy, some normal villi present |
| **Trophoblastic proliferation**| Diffuse, circumferential | Focal and slight |
| **Serum hCG** | Markedly elevated | Mildly elevated to normal |
| **Risk of Choriocarcinoma**| 2-3% risk | Minimal to none |

### Mnemonic to Remember Complete Mole Features
**COMPLETE**:
*   **C**ompletely swollen villi (Diffuse hydropic change)
*   **O**vum is empty (No maternal DNA)
*   **M**arkedly elevated hCG
*   **P**roliferation of trophoblasts is diffuse
*   **L**acks fetal parts
*   **E**nlarged uterus (Large for dates)
*   **T**wo percent (2-3%) risk of choriocarcinoma
*   **E**mpty of blood vessels (Avascular villi)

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
