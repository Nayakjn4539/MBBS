---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 426
---

# Arrhythmogenic Cardiomyopathy

Arrhythmogenic right ventricular cardiomyopathy (ARVC) is a classic genetic disorder of the myocardium that predominantly affects the right side of the heart, leading to life-threatening electrical and structural complications. 

#### **Etiology and Genetics**
*   **Inheritance Pattern:** It is classically an autosomal dominant disorder with variable penetrance. 
*   **Genetic Mutations:** The causal mutations most frequently involve genes encoding desmosomal junctional proteins (such as plakoglobin) located at the intercalated disk. 
*   Other mutations may involve proteins that interact with the desmosome, such as the intermediate filament desmin.

#### **Pathogenesis**
The defect in the desmosomal junctional proteins leads to mechanical instability of the cardiac myocytes at the intercalated disk. Under continuous mechanical stress of the cardiac cycle, the myocytes detach, degenerate, and undergo cell death. The lost muscle tissue is subsequently replaced by fat and fibrous tissue.

#### **Morphological Features**
*   **Gross Pathology:** 
    *   The right ventricular wall becomes severely attenuated (markedly thinned) due to the progressive loss of cardiac myocytes.
    *   There is classic dilation of the right ventricle, while the left ventricle often maintains a normal configuration (though left-sided involvement can occasionally occur).
*   **Microscopic Pathology (Histology):** 
    *   The hallmark finding is near-transmural replacement of the right ventricular free-wall by massive fatty infiltration and focal fibrosis.
    *   A Masson trichrome stain perfectly highlights this pathology, demonstrating the replacement of healthy myocardium (which stains red) by [[fibrosis]] (which stains blue) and fat (which appears as clear spaces). 
    *   *Important Caveat:* Although a mild [[mononuclear inflammation]] may be present around the degenerating cardiomyocytes, ARVC is **not** classified as an inflammatory cardiomyopathy.

> [!warning] Diagram Alert
> gross photograph showing dilation of the right ventricle and histologic section demonstrating replacement of myocardium by fibrosis and fat

#### **Clinical Features**
*   **[[Right-sided heart failure]]:** Due to the severe thinning and mechanical failure of the right ventricle. Occasionally, left-sided involvement leading to [[left-sided heart failure]] may also occur.
*   **Rhythm disturbances:** The fibrofatty tissue disrupts the normal electrical conduction pathways, leading to severe arrhythmias.
*   **[[Sudden cardiac death]]:** The generated arrhythmias can be highly unstable and are a notorious cause of unexpected sudden cardiac death.

#### **Special Variant: Naxos Syndrome**
Naxos syndrome is a specific, phenotypically distinct variant of arrhythmogenic cardiomyopathy. 
*   **Genetic basis:** It is strongly associated with specific plakoglobin mutations.
*   **Extracardiac Manifestations:** Patients present with the classic cardiac features of ARVC combined with prominent hyperkeratosis involving the plantar skin surfaces and palmar skin surfaces.

---

### **Summary Table: Arrhythmogenic Cardiomyopathy**

| Feature | Description |
| :--- | :--- |
| **Genetics** | Autosomal dominant disorder (variable penetrance); mutations in desmosomal junctional proteins (e.g., plakoglobin) or intermediate filament desmin. |
| **Pathophysiology** | Detachment and loss of myocytes at the intercalated disk. |
| **Microscopy** | Transmural replacement of myocardium with fatty infiltration and focal fibrosis (best seen on Masson trichrome stain). |
| **Gross Anatomy** | Severely attenuated right ventricular wall with dilation of the right ventricle. |
| **Major Complications** | Right-sided heart failure, rhythm disturbances, and sudden cardiac death. |
| **Associated Syndrome** | Naxos syndrome (ARVC + hyperkeratosis of palms/soles). |

> **Mnemonic for Arrhythmogenic Cardiomyopathy:**
> Remember **"FAT RV"**:
> **F** - **F**ibrofatty replacement
> **A** - **A**rrhythmias (and sudden death)
> **T** - **T**hinning of the ventricular wall
> **R** - **R**ight-sided heart failure
> **V** - **V**ariable penetrance (Autosomal Dominant)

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
