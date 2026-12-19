---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Malignancies
up: 297
---

# Yolksac tumours of ovary

### **Yolk Sac Tumor (Endodermal Sinus Tumor)**

**Yolk Sac Tumor**, also known as **Endodermal Sinus Tumor** (EST), is a highly malignant germ cell tumor of the ovary. It differentiates into extraembryonic tissues (yolk sac) and is the second most common malignant germ cell tumor of the ovary, though it is the most common malignant ovarian germ cell tumor in children.

### **Epidemiology**
*   **Incidence:** Accounts for a significant portion of malignant germ cell tumors.
*   **Age:** Primarily affects children, adolescents, and young women.
    *   Median age of diagnosis is **18–19 years**.
    *   It is the most common malignant germ cell tumor in the pediatric age group.

### **Pathogenesis**
*   **Origin:** Derived from **primitive germ cells** that differentiate into extraembryonic yolk sac structures.
*   **Genetics:** Often associated with **isochromosome 12p** or other chromosomal abnormalities, though less defined than in dysgerminomas.

### **Pathology**

#### **Gross Appearance**
*   **Size:** Usually large, encapsulated tumors (median size 15 cm).
*   **Consistency:** Solid with cystic areas.
*   **Color:** The cut surface is typically **soft, gray-yellow**, or friable.
*   **Features:** Extensive areas of **hemorrhage** and **necrosis** are common due to rapid growth.
*   **Laterality:** **100% Unilateral**.
    *   *Note:* Because it is almost strictly unilateral, biopsy of the contralateral ovary is **contraindicated** to avoid infertility caused by adhesions.

#### **Microscopic Appearance**
The histology shows a variety of patterns (reticular, festoon, polyvesicular vitelline), but specific diagnostic features include:
*   **Schiller-Duval Bodies:**
    *   **Pathognomonic feature** (though present in only ~50–75% of cases).
    *   A central capillary core surrounded by loose connective tissue and lined by tumor cells (primitive columnar cells), projecting into a cystic space lined by flattened cells.
    *   Resembles a **glomerulus** (glomeruloid-like structure).
    *   > [!warning] Diagram Alert
> Schiller-Duval body showing a central vessel surrounded by tumor cells within a cystic space, resembling a kidney glomerulus.
*   **Hyaline Globules:**
    *   Intracellular and extracellular eosinophilic globules.
    *   These globules contain **Alpha-fetoprotein (AFP)** and **alpha-1 antitrypsin**, demonstrable by immunohistochemistry.
*   **Pattern:** Often shows a **reticular** (mesh-like) or honeycomb pattern with microcysts.

### **Tumor Markers**
*   **Alpha-Fetoprotein (AFP):**
    *   Raised in almost 100% of cases.
    *   Levels correlate with tumor burden.
    *   Used for diagnosis, monitoring response to therapy, and detecting recurrence.
*   **Alpha-1 Antitrypsin:** Often positive on immunohistochemistry.
*   **hCG:** Usually negative (unless mixed with choriocarcinoma).

### **Clinical Features**
Due to the rapid growth of the tumor, presentation is often acute.
*   **Abdominal Pain:** Most common symptom; typically subacute pelvic pain due to capsular distension, hemorrhage, or necrosis.
*   **Acute Abdomen:** May present as an acute surgical emergency due to **torsion** or **rupture** (common).
*   **Abdominal Mass:** Rapidly enlarging pelvic or abdominal mass.
*   **Ascites:** Frequently present.
*   **Age:** Young girl or adolescent presenting with a mass and pain.

### **Diagnosis**
1.  **Tumor Markers:** Serum **AFP** is the specific marker.
2.  **Imaging (USG/CT/MRI):**
    *   Large, complex pelvic mass with solid and cystic components.
    *   **Doppler:** Low resistance flow (malignant neovascularization).
    *   **CT:** Check for liver metastasis or retroperitoneal lymphadenopathy.
3.  **Karyotyping:** Recommended in premenarchal girls to rule out gonadal dysgenesis (e.g., Swyer syndrome, Turner mosaicism).

### **Treatment**

#### **Surgical Management**
*   **Fertility-Sparing Surgery:** Standard of care for young women.
    *   **Unilateral Salpingo-oophorectomy (USO):** Removal of the affected ovary and tube.
    *   **Staging:** Peritoneal washings, omentectomy, and inspection of peritoneal surfaces.
    *   **Contraindication:** Do **NOT** biopsy the normal-looking contralateral ovary (risk of adhesions/infertility; tumor is unilateral).
*   **Radical Surgery:** Hysterectomy with bilateral salpingo-oophorectomy (TAH-BSO) is reserved for women who have completed childbearing or have advanced disease (though chemosensitivity often allows fertility preservation even in advanced stages).

#### **Chemotherapy**
*   Yolk sac tumors are **highly chemosensitive**.
*   **Indication:** Adjuvant chemotherapy is given in **ALL stages** (unlike dysgerminoma where Stage IA can be observed).
*   **Regimen (BEP):**
    *   **B**leomycin
    *   **E**toposide
    *   **P**latinum (Cisplatin)
*   **Cycles:** Usually 3 to 4 cycles.

### **Prognosis**
*   Historically, the prognosis was poor (almost fatal).
*   With the advent of **cisplatin-based combination chemotherapy** (BEP), the survival rate has improved dramatically (approaching 90–95% for early stages).
*   It has a worse prognosis compared to [[dysgerminoma]].

### **Summary Table: Yolk Sac Tumor vs. Dysgerminoma**

| Feature | **Yolk Sac Tumor (EST)** | **Dysgerminoma** |
| :--- | :--- | :--- |
| **Origin** | Germ cell (Extraembryonic differentiation) | Germ cell (Undifferentiated) |
| **Age** | Children, Teens | Teens, 20s |
| **Laterality** | **100% Unilateral** | Bilateral in 10–15% |
| **Marker** | **AFP** | **LDH**, PLAP, hCG (rarely) |
| **Microscopy** | **Schiller-Duval Bodies** | Lymphocytic infiltration |
| **Growth** | Rapid, aggressive | Rapid |
| **Chemo** | All Stages (BEP) | Stage IA may be observed |
| **Radiosensitivity** | No | Highly Radiosensitive |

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
