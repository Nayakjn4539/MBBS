---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 151
---

# Carcinoma Cervix in Pregnancy

### Epidemiology and Etiology

Carcinoma Cervix is one of the most common reproductive-tract malignancies diagnosed in pregnant women, accounting for up to 70% of gynecological cancers in this population.

- **Primary Agent:** Persistent infection with high-risk [[Human Papilloma Virus|Human papillomavirus]] (HPV), particularly types 16, 18, 31, 35, and 45.
- **Most Common Histology:** [[Squamous cell carcinoma]] (accounts for approximately 80% of cases, arising from the squamocolumnar junction).
- **Second Most Common Histology:** [[Adenocarcinoma]] (accounts for approximately 20% of cases, arising from the endocervix).

### Clinical Features

Women with early-stage disease are frequently asymptomatic, making routine prenatal screening critical. When symptomatic, the presentation includes:

- **Primary Symptoms:**
  - Vaginal bleeding (most common symptom, classically presenting as postcoital bleeding).
  - Foul-smelling or blood-stained `vaginal discharge (caused by infection of necrotic tumor tissue by saprophytic bacteria).
- **Advanced Stage Symptoms:**
  - Deep `pelvic pain (often unilateral, radiating to the hip or thigh).
  - Sciatic pain and unilateral leg [[edema]].
  - Flank pain secondary to `hydronephrosis.
- **Clinical Signs:**
  - **Exophytic growth:** Cauliflower-like, friable mass filling the vagina.
  - **Endophytic growth:** Barrel-shaped, stony hard cervix.
  - **Ulcerative lesion:** Large ulcer replacing the cervix.

**Mnemonic for the 4 Cardinal Signs of Cervical Cancer on Palpation:**
**H**ardly **F**orget **F**riable **B**leeding!

- **H**ardness (Induration)
- **F**ixation (Loss of mobility)
- **F**riability (Tissue breaks apart easily)
- **B**leeds on touch (Contact bleeding)

### Diagnosis and Evaluation

Diagnostic workup must be handled carefully to avoid harming the [[Human Chorionic Gonadotropin|fetus]] while adequately staging the `tumor.

- **Pap smear:** Standard screening test. Liquid-based cytology is widely used.
- **Colposcopy:** Indicated for any pregnant woman with high-grade squamous intraepithelial lesions (HSIL) or suspected invasive disease.
- **Cervical biopsy:** A targeted punch biopsy is safe during pregnancy and is the gold standard for confirming the diagnosis.
- **Endocervical curettage (ECC):** **Absolutely contraindicated** in pregnancy due to the high risk of disrupting the pregnancy.
- **Cold-knife conization:** Reserved strictly for cases where microinvasive carcinoma is suspected, or when biopsy results are discordant with cytology and invasive cancer cannot be ruled out. It carries a significant risk of `hemorrhage and `miscarriage.
- **Imaging:** [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) without gadolinium contrast is the imaging modality of choice to assess `myometrial invasion, parametrial extension, and lymph node metastasis safely during pregnancy. Chest X-ray (with abdominal shielding) is used to rule out pulmonary metastasis.

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for an abnormal pap smear in a pregnant patient leading to colposcopy and biopsy, explicitly omitting endocervical curettage

### Management Strategies

The management of [[Carcinoma of Cervix|cervical cancer]] in pregnancy is highly individualized and relies on a multidisciplinary approach. It depends heavily on three factors: the stage of the disease, the gestational age at diagnosis, and the mother's desire to preserve the pregnancy.

#### 1. Preinvasive Disease (CIN)

- Pregnant women diagnosed with [[Cervical intraepithelial neoplasia]] (CIN) are managed conservatively.
- Serial `Colposcopy` without biopsy (unless invasion is suspected) is performed each trimester.
- Definitive re-evaluation and treatment (e.g., LEEP or Conization) are deferred until 6 to 8 weeks postpartum.

#### 2. Microinvasive Disease (Stage IA1)

- If diagnosed via a cone biopsy with negative margins, the conization itself can serve as definitive therapy.
- The pregnancy can be carried to term, and a normal `vaginal delivery is generally permitted.

#### 3. Invasive Disease (Stage IB and Higher)

| Gestational Age at Diagnosis                                              | Management Protocol                                                                                                                                                                                                                                                                                                                                                                                               |
| :------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **First Trimester / Early Second Trimester** (< 20-24 weeks)              | Immediate definitive therapy is recommended. <br> • **Early Stages (IB-IIA):** Radical hysterectomy with `pelvic lymphadenectomy with the fetus in situ. <br> • **Advanced Stages (IIB-IV):** Primary `Chemoradiation (spontaneous abortion usually follows radiation).                                                                                                                                       |
| **Late Second Trimester / Third Trimester** (Approaching fetal viability) | Intentional delay in treatment is an option if the mother strongly desires to continue the pregnancy. <br> • Neoadjuvant chemotherapy (e.g., Cisplatin-based) may be used to halt disease progression while awaiting fetal lung maturity. <br> • Delivery is planned via `Classical cesarean section once fetal maturity is reached, followed immediately by definitive surgery or postpartum chemoradiation. |

### Route of Delivery for Invasive Disease

- **Classical cesarean section** (a vertical upper-segment incision) is the standard and required mode of delivery for women with invasive cervical cancer.
- **Vaginal Delivery is Contraindicated:** Passing the fetus through a cancerous cervix poses extreme risks of catastrophic `hemorrhage`, intractable cervical laceration, and catastrophic implantation of malignant cells into the episiotomy site or vaginal vault.
- In early-stage disease, a Cesarean hysterectomy (Cesarean delivery immediately followed by a Radical Hysterectomy and lymph node dissection) is typically performed in the same operative setting.

### Complications

- **[[Acute renal failure|Renal failure]] / Uremia:** The most common cause of mortality in patients with advanced cervical cancer, caused by tumor invasion compressing the ureters and leading to bilateral `hydronephrosis`.
- **Hemorrhage:** The second most common cause of death, frequently occurring when the highly vascular tumor ulcerates or is physically traumatized.
- **Pyometra:** A rare but serious complication involving the collection of pus within the uterine cavity, occurring when the endocervical canal becomes completely obstructed by the endophytic tumor growth.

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
