---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 288
---
# Dermoid Cysts

# [[Dermoid Cyst]] (Mature Cystic Teratoma)

**Dermoid cyst**, also known as **Mature Cystic Teratoma**, is the most common germ cell tumor of the ovary. It is a benign neoplasm comprised of well-differentiated tissues derived from all three germ cell layers (ectoderm, mesoderm, and endoderm).

### Epidemiology and Incidence
*   **Prevalence:** It accounts for approximately **10–20%** of all ovarian neoplasms.
*   **Age Group:** Most common ovarian tumor in the **reproductive age group** (median age 30 years). It is also the most common benign ovarian tumor diagnosed during **pregnancy**.
*   **Bilaterality:** Occurs bilaterally in **10–15%** of cases.

### Pathology
> [!warning] Diagram Alert
> Cross-section of a Dermoid Cyst showing the cyst wall, sebaceous material, hair, and the Rokitansky protuberance with a tooth

#### Gross Appearance
*   **Structure:** Usually a unilocular cyst with a smooth, thick, opaque, whitish capsule.
*   **Contents:** Filled with thick, yellow, greasy **sebaceous material** mixed with matted hair.
*   **Rokitansky Protuberance (Dermoid Plug):** A solid prominence/nipple-like structure projecting into the cyst cavity. This is the site where solid elements like **teeth**, bone, and hair are usually located. It is also the most common site for malignant transformation.
*   **Consistency:** Doughy or semi-solid at body temperature but solidifies at room temperature.

#### Microscopic Features
Tumors contain mature tissues from all three germ layers, though ectodermal elements predominate:
*   **Ectoderm (Predominant):** Skin, hair follicles, sebaceous glands, sweat glands, neural tissue (glia), teeth.
*   **Mesoderm:** Bone, cartilage, smooth muscle, fat.
*   **Endoderm:** Gastrointestinal epithelium, thyroid tissue, bronchial tissue.

### Clinical Features
*   **Asymptomatic:** Most cases (approx. 50%) are asymptomatic and discovered incidentally on ultrasound or during a physical exam.
*   **Abdominal Pain:** Usually mild, constant, or dull ache. Acute severe pain suggests complications like **torsion**.
*   **Abdominal Mass:** May be palpable if large. Because of the high fat content, these cysts are lighter and often float anterior to the uterus (unlike other ovarian masses which are usually posterior in the Pouch of Douglas).

### Diagnosis and Imaging

#### 1. Ultrasound (Investigation of Choice)
> [!warning] Diagram Alert
> Ultrasound appearance of a Dermoid Cyst illustrating the "Tip of the Iceberg" sign and acoustic shadowing

*   **Appearance:** Cystic mass with focal high-amplitude echoes.
*   **Pathognomonic Signs:**
    *   **Rokitansky Protuberance (Dermoid Plug):** Echogenic nodule producing an acoustic shadow.
    *   **Tip of the Iceberg Sign:** Only the anterior surface of the echogenic sebaceous material/hair is seen; the posterior aspect is obscured by acoustic shadowing.
    *   **Dot and Dash Pattern:** Hyperechoic lines and dots representing hair in different planes.
    *   **Fat-Fluid Level:** Interface between the supernatant sebum and aqueous fluid.

#### 2. X-ray
*   May show calcifications (teeth or bone) in the pelvic area. This finding is **diagnostic** for teratoma.

#### 3. CT/MRI
*   **CT:** High sensitivity for fat detection (negative Hounsfield units).
*   **MRI:** High signal intensity on T1 that persists on T2 (fat signal); signal drops on fat-suppressed images.

### Complications

| Complication | Frequency | Notes |
| :--- | :--- | :--- |
| **Ovarian Torsion** | **Most Common** (~15%) | Due to the long pedicle and moderate size/weight (fat content makes them float). Common in pregnancy and puerperium. |
| **Rupture** | Rare (1–2%) | Causes leakage of sebaceous material leading to **Chemical Peritonitis** and granulomatous reaction. |
| **Infection** | Rare (~1%) | Usually secondary to Salmonella typhi or coliforms. |
| **Malignancy** | Rare (0.5–2%) | Occurs mostly in women >40 years. The most common malignancy is **[[Squamous Cell Carcinoma]]** arising from the ectoderm. |
| **Hemolytic Anemia** | Rare | Autoimmune hemolytic anemia which resolves after tumor removal. |

### Management

#### 1. Surgical Management (Standard of Care)
*   **Indication:** Risk of torsion, rupture, and potential (though low) malignancy.
*   **Procedure:**
    *   **Ovarian Cystectomy (Treatment of Choice):** Removal of the cyst while preserving normal ovarian tissue. This is feasible because a plane of cleavage usually exists between the cyst wall and the ovarian stroma. Crucial for fertility preservation in young women.
    *   **Oophorectomy:** Considered in postmenopausal women or if the ovary is unsalvageable.
    *   **Route:** **Laparoscopic Cystectomy** is the gold standard for benign dermoids.
    *   **Precaution:** Use an **Endobag** during removal to prevent spillage of sebaceous contents, which causes chemical peritonitis. Thorough peritoneal lavage is mandatory if spill occurs.

#### 2. Management in Pregnancy
*   It is the most common ovarian tumor diagnosed in pregnancy.
*   **Elective Surgery:** Ideally performed in the **second trimester** (14–16 weeks) to avoid torsion (which is most common in the puerperium due to the rapid decrease in uterine size) and to avoid obstructing labor.
*   **Emergency Surgery:** Performed immediately if torsion or rupture occurs, regardless of gestational age.

### Specialized Variants (Monodermal Teratomas)
Occasionally, a teratoma may be composed predominantly of a single tissue type:
1.  **Struma Ovarii:** Composed mainly of **thyroid tissue**. Can secrete thyroxine and cause [[Thyrotoxicosis]] (approx. 5% of cases).
2.  **Ovarian Carcinoid:** Arises from argentaffin cells (gut origin). Can cause **[[Stomach - Carcinoid Syndrome|Carcinoid Syndrome]]** (flushing, diarrhea) without liver metastasis because ovarian venous drainage bypasses the portal circulation (drains directly into IVC/Renal vein).

### Mnemonics
**"DERMOID"**
*   **D**ental elements (teeth)
*   **E**ctodermal origin (predominant)
*   **R**okitansky protuberance
*   **M**ost common germ cell tumor
*   **O**ily (sebaceous) contents
*   **I**ceberg sign (USG)
*   **D**on't spill! (Chemical peritonitis)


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
