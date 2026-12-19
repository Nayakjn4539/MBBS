---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 17
---

# Trophoblast

### Embryology and Differentiation of the Trophoblast
The trophoblast is the outer cell layer of the [[blastocyst]] that mediates [[implantation]] and subsequently develops into the major functional components of the placenta. During early embryogenesis and placentation, the trophoblast differentiates into three distinct cellular lineages:
*   **Cytotrophoblast:** These are the primitive, mononuclear progenitor cells. They are highly proliferative, possess mitotic activity, and serve as the stem cell layer for other trophoblastic lineages. They do not secrete [[human chorionic gonadotropin]] (hCG).
*   **Syncytiotrophoblast:** A multinucleated, highly differentiated outer syncytial layer formed by the fusion of cytotrophoblasts. This layer directly contacts maternal blood in the intervillous space and is the primary site of peptide hormone and steroid hormone production.
*   **Intermediate trophoblast:** These cells invade the decidua, myometrium, and maternal spiral arteries to anchor the placenta and remodel the maternal vasculature. They secrete hCG, though in much smaller quantities than syncytiotrophoblasts, and are the primary source of human placental lactogen (hPL).

### Development of Chorionic Villi
The proliferation and structural organization of trophoblastic cells lead to the formation of chorionic villi, which are the functional units of the placenta. 
1.  **Primary villi:** Consist of a solid core of cytotrophoblast covered by an outer layer of syncytiotrophoblast.
2.  **Secondary villi:** Formed when the extraembryonic mesoderm invades the center of the solid trophoblast columns.
3.  **Tertiary villi:** Formed once [[angiogenesis]] begins and [[blood vessels]] develop within the mesenchymal cores, establishing functional fetal-placental circulation by approximately the 17th day after fertilization.

> [!warning] Diagram Alert
> Cross-section of primary, secondary, and tertiary chorionic villi showing the progression of trophoblast layers, extraembryonic mesoderm invasion, and the formation of fetal blood vessels

> **Mnemonic for Villous Development:** **P-S-T = C-M-B**
> *   **P**rimary = **C**ells only (Cytotrophoblast + Syncytiotrophoblast)
> *   **S**econdary = **M**esoderm core added
> *   **T**ertiary = **B**lood vessels added

### Functions of the Trophoblast
#### 1. Endocrine Function
The syncytiotrophoblast acts as the major endocrine organ of pregnancy, secreting essential hormones that maintain the gestation:
*   **Human Chorionic Gonadotropin (hCG):** A glycoprotein that maintains the [[corpus luteum]] in early pregnancy, ensuring continued [[progesterone]] secretion until the luteal-placental shift occurs (at 8–10 weeks). Its alpha-subunit is identical to LH, FSH, and TSH, while its beta-subunit is specific. Maximum levels are reached at 60–70 days of gestation.
*   **Human Placental Lactogen (hPL):** Induces maternal [[Metabolic Syndrome|insulin resistance]] to ensure adequate glucose supply to the fetus.
*   **Steroidogenesis:** The placenta produces large amounts of [[estrogen]] and progesterone. 

#### 2. Immunological Tolerance
A fetus is a semi-allograft, yet it avoids rejection by the maternal immune system due to the unique properties of the trophoblast:
*   **Absence of classical antigens:** The villous trophoblasts are immunologically inert because they lack classical [[Major Histocompatibility Complex]] (MHC) class I and class II antigens.
*   **Expression of non-classical antigens:** The invasive extravillous cytotrophoblasts express specific non-classical HLA class I molecules: HLA-E, HLA-F, and HLA-G. These interact with uterine decidual natural killer cells (uNK cells) to simultaneously permit adequate trophoblast invasion and prevent maternal immune destruction.

### Pathology: Gestational Trophoblastic Disease (GTD)
Abnormal proliferation of trophoblastic tissue results in a spectrum of conditions collectively termed [[gestational trophoblastic disease]]. 

#### Hydatidiform Moles (Molar Pregnancy)
These are characterized by hydropic degeneration of chorionic villi and trophoblastic hyperplasia. They are classified into complete and partial moles based on genetic and morphological differences.

| Feature | Complete Hydatidiform Mole | [[Hydatidiform Mole - Partial#Partial Hydatidiform Mole\|Partial Hydatidiform Mole]] |
| :--- | :--- | :--- |
| **Karyotype** | Diploid (46,XX or 46,XY) - entirely paternal origin (diandry). | Triploid (69,XXX or 69,XXY) - maternal and paternal origin (dispermy). |
| **Embryo/Fetal tissue** | Absent. | Often present. |
| **Villous Edema** | Widespread and diffuse. | Variable and focal. |
| **Trophoblastic Proliferation** | Diffuse, slight to severe atypia. | Focal, slight to moderate atypia. |
| **Clinical Presentation** | Uterus large for dates, highly elevated hCG (>100,000 mIU/mL), high risk of theca-lutein cysts (25-30%). | Uterus small for dates, missed abortion presentation, slight hCG elevation. |
| **p57^KIP2 Immunostaining** | Negative (lacks maternally imprinted gene product). | Positive. |
| **Risk of Malignancy** | High (15-20% develop [[gestational trophoblastic neoplasia]]). | Low (1-5%). |

#### Gestational Trophoblastic Neoplasia (GTN)
When trophoblastic diseases undergo malignant transformation, they form GTN, requiring staging and chemotherapy.
*   **[[Invasive Mole]] (Chorioadenoma destruens):** Characterized by extensive tissue invasion by trophoblast and whole chorionic villi deep into the myometrium. It can perforate the uterus, causing massive intraperitoneal hemorrhage.
*   **[[Choriocarcinoma]]:** A highly aggressive, purely epithelial tumor composed of a biphasic proliferation of cytotrophoblast and syncytiotrophoblast with a complete absence of chorionic villi. It secretes very high levels of hCG and most commonly metastasizes to the [[Anantomical development of lungs|lungs]] (80%), followed by the vagina (30%).
*   **Placental Site Trophoblastic Tumor (PSTT):** A rare variant arising from intermediate trophoblast cells at the placental implantation site. Unlike other GTNs, it produces relatively low hCG but secretes human placental lactogen (hPL). It is notoriously resistant to chemotherapy; hence, [[hysterectomy]] is the preferred treatment.

#### Clinical Complications of Trophoblastic Evacuation
During the surgical evacuation of a [[hydatidiform mole]] (especially large ones), systemic embolization of the tissue can occur.
*   **Acute pulmonary insufficiency:** Caused by pulmonary embolization of trophoblastic cells. Symptoms include acute chest pain, tachycardia, tachypnea, and dyspnea developing 4–6 hours post-evacuation. 
*   **Thyroid Storm:** Due to the structural similarity between the alpha-subunit of hCG and TSH, massive amounts of hCG can hyperstimulate the thyroid, causing [[thyrotoxicosis]]. Anesthesia or surgical stress during evacuation can trigger a life-threatening thyroid storm.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
