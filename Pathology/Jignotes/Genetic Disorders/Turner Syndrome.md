---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 119
---

# Turner Syndrome

> [!warning] Diagram Alert
> Karyotype and physical manifestations of a phenotypic female with Turner syndrome

### Definition and Genetics
* **Turner syndrome** is a cytogenetic disorder involving the sex chromosomes.
* It is characterized by complete or partial **monosomy** of the [[Abnormal sex chromosome Constitutions|X-chromosome]] in a phenotypic female, giving a typical karyotype of **45,X0** (or 45,X).
* It is the most common sex chromosome abnormality seen in females.

### Clinical Manifestations
Patients typically present with a spectrum of developmental, reproductive, and systemic abnormalities:

* **Reproductive and Sexual Development:**
  * **Primary amenorrhoea**: Turner syndrome is the most common cause of primary amenorrhoea.
  * **Hypogonadism**: Characterized by underdeveloped gonadal structures.
  * **Streaked ovaries**.
  * Absence of menstruation and poor or small breast development.
* **Skeletal and Physical Abnormalities:**
  * **[[Short stature]]**.
  * **Webbed neck**: This develops as a result of [[lymphedema]] following the resolution of a cystic hygroma.
  * **Cubitus valgus**: Increased carrying angle of the elbow.
  * Widely spaced nipples.
  * **Short 4th metacarpal**.
* **Systemic Features:**
  * **Cardiac abnormalities**.
  * **Cystic hygroma**.
  * **Lymphedema**.
  * **Normal intelligence**: Unlike many other chromosomal aneuploidies, intelligence is typically unaffected.

### Associated Risks and Complications
Individuals with Turner syndrome have a higher risk for developing specific secondary conditions:
* **[[Breast cancer]]**.
* **Extragonadal germ cell tumors**.
* **[[Autoimmune diseases]]**, most notably **[[systemic lupus erythematosus]]** (SLE).

### Laboratory Investigations and Diagnosis

| Investigation | Pathological Findings |
| :--- | :--- |
| **Barr body examination** | **Absent Barr bodies** (Normal phenotypic females have one inactive X chromosome visible as a [[Chromosomal Sex\|Barr body]], but 45,X0 females have none). |
| **Karyotyping** | Confirms the diagnosis by revealing the absence of one X chromosome, classically showing **45,X0**. |

### Mnemonic: "CLOWNS"
To easily recall the clinical manifestations of Turner syndrome:
* **C** - **Cubitus valgus** & **Cardiac abnormalities**
* **L** - **Lymphedema**
* **O** - **[[Ovaries]]** (streaked)
* **W** - **Webbed neck** & **Widely spaced nipples**
* **N** - **Normal intelligence** & **No menstruation**
* **S** - **Short stature** & **Short 4th metacarpal**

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
