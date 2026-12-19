---
status: pending
tags: []
subject: Gynaecology
topic: Common Gynaecological Conditions
up: 145
---


# Endometrial Biopsy (EB)

**Endometrial Biopsy** is a diagnostic procedure performed to obtain a tissue sample from the lining of the [[uterus]] (the endometrium) for histopathological examination. It is currently the accepted first step in evaluating a patient with Abnormal Uterine Bleeding (AUB) or suspected endometrial pathology.

It is predominantly an outpatient/office procedure that is simple, quick, safe, inexpensive, and usually does not require anesthesia.

---

### Indications

The primary goal is to rule out malignancy or hyperplasia and to assess functional status.

*   **Abnormal Uterine Bleeding (AUB):**
    *   Women > 40 years of age (or > 35 years with risk factors).
    *   **Postmenopausal Bleeding (PMB):** Primary investigation when transvaginal ultrasonography (TVS) demonstrates an endometrial thickness (ET) $\ge 4\text{ mm}$ (or $\ge 5\text{ mm}$) or focal endometrial irregularity.
    *   Women with risk factors for endometrial cancer: [[Obesity]], [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]], Lynch Syndrome, [[Diabetes Mellitus]], nulliparity.
    *   Persistent bleeding despite medical therapy.
*   **Screening and Oncological Evaluation**
    - **Tamoxifen Therapy:** Unscheduled uterine bleeding in breast cancer patients on Tamoxifen (due to its estrogenic effect on the endometrium).
	- **Lynch II Syndrome (HNPCC):** Annual screening in high-risk women starting at age 35.
	- **Follow-up of Endometrial Hyperplasia:** Monitoring response during medical therapy (e.g., high-dose progestins or LNG-IUS) for hyperplasia without atypia or fertility-sparing conservative management of atypical hyperplasia.
*   **Infertility Evaluation:**
    *   **Ovulation Detection:** Confirmation of ovulation by detecting secretory endometrium (presence of progesterone effect).
    *   **Luteal Phase Defect (LPD):** Diagnosed if the histologic dating lags behind the menstrual dating by > 2 days (Though reliability is debated in modern practice).
    *   **Genital Tuberculosis (TB):** Suspected in cases of unexplained infertility or PID in virgins.
*   **Monitoring/Follow-up:**
    *   Women on **Tamoxifen** therapy (if bleeding occurs).
    *   Follow-up of **[[Endometrial Hyperplasia]]** on medical management.
*   **Cytology Discordance:**
    *   Evaluation of Atypical Glandular Cells (AGC) on **Pap Smear** in women > 35 years.

> [!warning] Diagram Alert
> Flowchart showing the algorithm for evaluating Abnormal Uterine Bleeding, placing Endometrial Biopsy as the first line of investigation for women >40 years.
```mermaid
flowchart TD
    %% Main Node
    Root["INDICATIONS FOR ENDOMETRIAL BIOPSY"]

    %% Primary Categories
    Root --> CategoryA["AUB / PMB EVALUATION"]
    Root --> CategoryB["MALIGNANCY RISK / SCREEN"]
    Root --> CategoryC["INFECTIONS & OTHER CAUSES"]

    CategoryA ~~~ CategoryB
    CategoryB ~~~ CategoryC

    %% AUB / PMB Evaluation
    CategoryA --> A1["PMB (ET ≥4-5 mm)"]
    CategoryA --> A2["AUB in age >35-45 yrs"]
    CategoryA --> A3["Persistent AUB >6 mos"]
    CategoryA --> A4["Refractory to medical Rx"]

    A1 ~~~ A2
    A2 ~~~ A3
    A3 ~~~ A4

    %% Malignancy Risk / Screen
    CategoryB --> B1["Atypical Hyperplasia"]
    CategoryB --> B2["Tamoxifen therapy"]
    CategoryB --> B3["PCOS & Obesity"]
    CategoryB --> B4["Lynch II Syndrome"]

    B1 ~~~ B2
    B2 ~~~ B3
    B3 ~~~ B4

    %% Infections & Other Causes
    CategoryC --> C1["Genital TB"]
    CategoryC --> C2["Luteal Phase Defect (LPD)*"]
    CategoryC --> C3["Infertility Workup*"]

    C1 ~~~ C2
    C2 ~~~ C3
```
---

### Contraindications
#### Absolute Contraindications
1. **Intrauterine Pregnancy:** Risk of accidental disruption, abortion, or fetal loss.
2. **Acute [[Pelvic Inflammatory Disease]] (PID):** Risk of introducing infection into the upper genital tract and inducing pelvic peritonitis.
3. **Acute Purulent Cervicovaginitis / Active Lower Genital Infection:** Risk of ascending infection.
#### Relative Contraindications
1. **Severe Cervical Stenosis:** May require paracervical block, pre-procedure cervical priming with prostaglandins (e.g., Misoprostol $400\ \mu\text{g}$), or ultrasound-guided dilation.
2. **Severe Coagulopathy or Active Anticoagulant Therapy:** Higher risk of sustained intrauterine bleeding; requires correction of coagulation profiles prior to procedure.
3. **Morbid Anxiety / Severe Pain Intolerance:** May require formal anesthesia or hysteroscopic evaluation in an operating theater.

---

### Timing of the Biopsy
The timing depends on the indication for the procedure:

| Indication | Optimal Timing | Reasoning |
| :--- | :--- | :--- |
| **Infertility / Ovulation** | Pre-menstrual (Days 21–23 or 2–3 days before menses) | To demonstrate secretory changes indicating ovulation occurred. |
| **Luteal Phase Defect** | Days 24–26 of cycle | To assess if endometrial maturation matches cycle days. |
| **Genital Tuberculosis** | Late secretory phase (Premenstrual) | Granulomas are best seen in the late secretory phase. |
| **Abnormal Uterine Bleeding** | Any time (avoid heavy flow) | To detect hyperplasia or malignancy. |
| **[[Amenorrhea]]** | Any time | To investigate the cause (e.g., TB, atrophy). |

---

### Instruments Used
Several devices are available for endometrial sampling. They generally rely on suction/aspiration.

1.  **Pipelle (Pipelle de Cornier):**
    *   **Description:** A flexible, disposable polypropylene sheath (3.1 mm diameter) with an internal piston/plunger.
    *   **Mechanism:** Withdrawal of the piston creates a vacuum/suction to aspirate tissue.
    *   **Advantages:** inexpensive, causes less cramping, high patient acceptance, no anesthesia needed, high sensitivity (90–98%).
2.  **Novak’s Curette**:
    *   **Description:** A rigid metallic cannula with a serrated/toothed tip.
    *   **Use:** Often used for atrophic endometrium or when a robust sample is needed. Requires attachment to a suction syringe.
3.  **Vabra Aspirator**:
    *   **Description:** Metal cannula attached to an electric vacuum pump.
    *   **Use:** Provides a large sample but is more painful and expensive.
4.  **Karman Cannula**:
    *   **Description:** Flexible plastic cannula, often used in India and developing countries for aspiration.

| Instrument          | Description & Mechanism                                                                                                                    | Key Characteristics & Usability                                                                               |
| :------------------ | :----------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------ |
| **Pipelle Sampler** | Flexible polypropylene sheath ($2\text{--}4\text{ mm}$ diameter) with an internal plunger creating negative pressure aspirational suction. | Most common worldwide; minimal discomfort; no cervical dilation needed; $90\text{-}98\%$ diagnostic accuracy. |
|**Karman Cannula / Vabra Aspirator**|Semi-rigid or rigid plastic cannula attached to an aspiration syringe or electric vacuum pump.|Widely used in India; provides larger tissue volume.|
|**Novak Endometrial Curette**|Hollow metallic cannula with a subterminal notched, serrated whistle tip; requires syringe attachment for suction.|Rigid metal construction; excellent for sclerotic or stenotic postmenopausal cervices.|
|**Sharman / Kevorkian Curette**|Narrow, rigid metallic curettes designed for scraping small representative strips.|Useful for targeted scraping without formal cervical dilation.|

> [!warning] Diagram Alert
> Illustration of a Pipelle device showing the outer sheath and inner plunger. Another image showing the Novak's curette with its serrated tip.
#### Ancillary Surgical Equipment
- **Cusco's Bivalve Speculum or Sims' Speculum:** For vaginal wall retraction and cervical exposure.
- **Single-Toothed Tenaculum or Vulsellum Forceps:** Applied to the anterior lip of the cervix to steady and align the uterocervical axis.
- **Graduated Metallic Uterine Sound:** Used to measure uterocervical length and determine uterine version (anteverted vs. retroverted).
---

## Step-by-Step Operative Technique
```mermaid
flowchart TD
    %% Endometrial Biopsy (EB) - Step-by-Step Operative Technique

    A["<b>1. PRE-PROCEDURE PREPARATION</b><br/>• Informed consent & empty bladder<br/>• Bimanual pelvic exam (assess uterine size, position, version)<br/>• Pre-medication: NSAID (Naproxen/Mefenamic acid) 30 min prior"]

    B["<b>2. EXPOSURE & ASEPTIC CLEANING</b><br/>• Position: Dorsal lithotomy position<br/>• Speculum insertion (Cusco's or Sims')<br/>• Cervical cleansing with povidone-iodine<br/>• Optional Paracervical Block (5 mL 1% Lidocaine at 4 & 8 o'clock)"]

    C["<b>3. CERVICAL STABILIZATION</b><br/>• Grasp anterior lip of cervix with Tenaculum / Vulsellum<br/>• Gentle traction to straighten uterocervical angle<br/>• Uterine sounding to record uterocervical length"]

    D["<b>4. SAMPLING PROCEDURE</b><br/>• Gently advance Pipelle / Novak curette to uterine fundus<br/>• Withdraw plunger fully to generate negative pressure vacuum<br/>• Rotate device 360° continuously while making 4-quadrant in-and-out strokes<br/><i>(Anterior, Posterior, Laterals, Fundus)</i>"]

    E["<b>5. SPECIMEN FIXATION & TRANSFER</b>"]

    E1["<b>10% Formalin</b><br/>Histopathology"]
    E2["<b>Normal Saline</b><br/>AFB Culture / TB-PCR"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> E1
    E --> E2

    classDef stepNode fill:#f8f9fa,stroke:#343a40,stroke-width:1px,color:#212529;
    classDef headerNode fill:#e9ecef,stroke:#495057,stroke-width:2px,color:#212529;
    classDef specNode fill:#e3f2fd,stroke:#1565c0,stroke-width:1px,color:#0d47a1;

    class A,B,C,D stepNode;
    class E headerNode;
    class E1,E2 specNode;
```

> [!Warning] Diagram alert: 
> Pipelle endometrial biopsy device inserted transcervically into the uterine cavity with internal plunger withdrawal creating suction.

### Specimen Fixation Protocols
1. **Histopathology:** Place tissue immediately in **10% Buffered Formalin**.
2. **Microbiology (Genital Tuberculosis):**
    - Place tissue sample in **Normal Saline** for Acid-Fast Bacilli (AFB) culture.
    - Perform **Nucleic Acid Amplification Test (NAAT) / PCR (Xpert MTB/RIF assay)** for rapid, high-sensitivity detection of _Mycobacterium tuberculosis_.

---

## Histopathological Interpretation & Clinical Findings
```mermaid
flowchart TD
    %% Main Header
    Main["<b>HISTOLOGY INTERPRETATION GUIDE</b>"]

    %% 1. Establish clean downward lines from parent to phase nodes
    Main --> P["<b>PROLIFERATIVE</b><br/>(ESTROGEN)"]
    Main --> S["<b>SECRETORY</b><br/>(PROGESTERONE)"]
    Main --> A["<b>ATROPHIC / HYPERPLASTIC</b>"]

    %% Proliferative Phase Branches
    P --> P1["Straight tubular glands"]
    P --> P2["Columnar cells"]
    P --> P3["Pseudostratified nuclei"]

    %% Proliferative Vertical Stacking
    P1 ~~~ P2
    P2 ~~~ P3

    %% Secretory Phase Branches
    S --> S1["Subnuclear vacuolation<br/>(1st sign of ovulation)"]
    S --> S2["Tortuous corkscrew / sawtooth glands"]
    S --> S3["Predecidual stroma"]

    %% Secretory Vertical Stacking
    S1 ~~~ S2
    S2 ~~~ S3

    %% Atrophic / Hyperplastic Branches
    A --> A1["Thin, inactive (Atrophy)"]
    A --> A2["Swiss-cheese cystic pattern"]
    A --> A3["Nuclear atypia"]

    %% Atrophic / Hyperplastic Vertical Stacking
    A1 ~~~ A2
    A2 ~~~ A3

    %% Styling
    classDef header fill:#e9ecef,stroke:#495057,stroke-width:2px,color:#212529;
    classDef phase fill:#e3f2fd,stroke:#1565c0,stroke-width:1px,color:#0d47a1;
    classDef detail fill:#f8f9fa,stroke:#343a40,stroke-width:1px,color:#212529;

    class Main header;
    class P,S,A phase;
    class P1,P2,P3,S1,S2,S3,A1,A2,A3 detail;
```

### 1. Normal Cyclical Endometrium
- **Proliferative Phase:** Tubular, straight glands lined by pseudostratified columnar epithelium with abundant mitotic figures.
- **Secretory Phase:**
    - **First sign of ovulation:** Subnuclear glycogen vacuolation in glandular epithelial cells.
    - **Late Secretory:** Glands become tortuous, corkscrew- or sawtooth-shaped with intraluminal eosinophilic secretions and stroma undergoing predecidual transformation.
### 2. Endometrial Hyperplasia
Classification is based on architecture (simple vs. complex) and cytologic nuclear atypia:

|WHO Hyperplasia Category|Histological Architectural & Cytological Features|Malignant Progression Risk|
|:--|:--|:--|
|**Simple Hyperplasia without Atypia**|Abundant stroma, cystically dilated glands ("Swiss-cheese appearance").|**1%**|
|**Complex Hyperplasia without Atypia**|Crowded, back-to-back glands with structural complexity, scanty stroma, no atypia.|**3%**|
|**Simple Hyperplasia with Atypia**|Cystic glands with nuclear stratification, pleomorphism, loss of polarity, prominent nucleoli.|**8%**|
|**Complex Hyperplasia with Atypia**|Marked glandular crowding, severe cytologic atypia, irregular nuclear contours.|**29%**|

### 3. Endometrial Adenocarcinoma
- Characterized by confluent back-to-back malignant glands without intervening stroma, cribriform pattern, myometrial invasion, and cellular atypia.
- Most common type: **Endometrioid Adenocarcinoma (Type 1)**.
- Most aggressive types: **Clear Cell Carcinoma and Papillary Serous Carcinoma (Type 2)**.
### 4. Genital Tuberculosis
- Presence of non-caseating or caseating granulomas composed of epithelioid cells, Langhans multinucleated giant cells, and peripheral lymphocytic rim in the endometrial stroma.
### 5. Atrophic Endometrium
- Scanty, thin, inactive glands lined by low cuboidal epithelium with dense fibrotic stroma (most common global finding in postmenopausal bleeding).

---

## Complications & Management

|Complication|Pathophysiology & Features|Preventive & Therapeutic Management|
|:--|:--|:--|
|**Uterine Perforation**|Sudden loss of resistance or passage of instrument beyond expected length.|Stop procedure immediately. If caused by a blunt Pipelle, observe vitals expectantly. If caused by sharp curette with suspected bowel/vessel injury, perform diagnostic laparoscopy.|
|**Vasovagal Syncope (Cervical Shock)**|Bradycardia and hypotension due to vagal stimulation during cervical traction or dilation.|Place in Trendelenburg position; administer IV Atropine $0.6\text{ mg}$ if persistent.|
|**Uterine Hemorrhage**|Trauma to uterine vessels or bleeding from hypervascular lesions.|Bimanual uterine compression, administration of uterotonics (Oxytocin/Misoprostol), or vaginal packing.|
|**Post-Procedural Sepsis / Endometritis**|Introduction of vaginal pathogens into the uterine cavity.|Prophylactic oral Doxycycline $100\text{ mg}$ twice daily or broad-spectrum antibiotics if infection arises.|
|**Uterine Synechiae (Asherman Syndrome)**|Overzealous curettage injuring the basal layer (_stratum basalis_).|Avoid aggressive scraping; manage synechiae with hysteroscopic adhesiolysis and post-op estrogen therapy.|

---

## Comparative Analysis: EB vs. D&C vs. Hysteroscopic Biopsy

| Feature                        | Office Endometrial Biopsy (Pipelle)          | Dilatation and Curettage (D&C)                                   | Hysteroscopy with Directed Biopsy                                    |
| :----------------------------- | :------------------------------------------- | :--------------------------------------------------------------- | :------------------------------------------------------------------- |
| **Anesthesia Requirement**     | None or local paracervical block.            | General or regional anesthesia required.                         | Paracervical block or local anesthesia.                              |
| **Setting**                    | Outpatient clinic / Office procedure.        | Operation Theater (OT).                                          | Office or Day-care OT.                                               |
| **Cervical Dilation**          | Unnecessary in $95\%$ of patients.           | Mandatory serial dilatation with Hegar dilators up to size 8–10. | Not required for diagnostic scopes ($3\text{-}5\text{ mm}$).         |
| **Intrauterine Visualization** | Blind technique.                             | Blind technique; samples $<50\%$ of cavity in $>50\%$ cases.     | **Direct visualization (Gold Standard)**.                            |
| **Diagnostic Accuracy**        | $90\text{-}98\%$ for diffuse global lesions. | Moderate; can miss focal polyps or small submucosal fibroids.    | **Highest sensitivity ($>98\%$)** for both focal and global lesions. |
|**Primary Indications**|Initial evaluation of AUB, PMB, and screening.|Acute severe hemorrhage control, cervical stenosis, failed office EB.|Focal intrauterine lesions (polyps, submucous myomas, synechiae).|

---

### Mnemonic for Indications of Endometrial Biopsy
**"A TIP"**
*   **A** - **A**bnormal Uterine Bleeding (AUB) / **A**menorrhea
*   **T** - **T**uberculosis (Genital TB) / **T**amoxifen monitoring
*   **I** - **I**nfertility (Ovulation check)
*   **P** - **P**ostmenopausal Bleeding / **P**re-malignant screening (Lynch)
### Key Exam Pearls #pgobg
- **First Sign of Ovulation on EB:** Subnuclear/basal vacuolation.
- **Gold Standard for Endometrial Pathology:** Hysteroscopy-guided directed biopsy.
- **Most Common Histological Type of Endometrial Cancer:** Endometrioid Adenocarcinoma.
- **Most Malignant Variant:** Clear Cell & Papillary Serous Carcinoma.
- **Gold Standard Fixative for Histopathology:** 10% Formalin.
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
