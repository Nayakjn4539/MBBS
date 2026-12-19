---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 824
---

# Choriocarcinoma

`Choriocarcinoma is an extremely aggressive, highly vascular [[malignant tumour]] composed of anaplastic [[trophoblastic cells]]. In the context of the female genital tract, it is the most malignant form of [[Gestational Trophoblastic Disease]] (GTD). It mimics `placental tissue but uniquely lacks the formation of true `chorionic villi.

### Classification and Origins

Based on the cellular origin, `Choriocarcinoma` can be broadly classified into two distinct types which share identical morphology but have vastly different clinical behaviors:

1. **Gestational Choriocarcinoma:** Arises from `fetal trophoblasts related to a previous normal or abnormal pregnancy.
2. **Non-gestational Choriocarcinoma (Germ Cell Origin):** Arises de novo from pluripotent germ cells inside the `ovary (or testis in males).

**Preceding Conditions for Gestational Choriocarcinoma:**

- 50% of cases arise following a [[hydatidiform mole]] (particularly a `complete mole, which carries a 2% risk of progression to choriocarcinoma).
- 25% follow a previous [[abortion]].
- 22% follow a normal pregnancy.
- The remainder arise from an [[ectopic pregnancy]].

---

### Gross Morphology

- Presents as a bulky, soft, fleshy, and extensively haemorrhagic mass.
- The tumour heavily invades the underlying `myometrium and [[blood vessels]].
- Due to rapid growth outstripping its blood supply, it frequently undergoes massive ischaemic necrosis, sometimes leaving only a small fibrotic scar in the uterus while extensive metastatic deposits flourish elsewhere.
- May manifest simply as a dark, blood clot-like lesion in the uterine cavity.

---

### Microscopic Features

> [!warning] Diagram Alert
> Microscopic illustration of Choriocarcinoma showing a biphasic population of pale cytotrophoblasts and large, multinucleated syncytiotrophoblasts amidst extensive lakes of haemorrhage and necrotic debris, with a complete absence of chorionic villi.

The histological hallmark of `Choriocarcinoma` is a purely epithelial malignancy with a dimorphic (biphasic) population of malignant trophoblasts heavily admixed with blood:

- **Cytotrophoblasts:**
  - These are regular, polygonal cells growing in solid cords and masses.
  - They feature distinct cell borders, clear to pale cytoplasm, and a single, uniform central nucleus.
- **Syncytiotrophoblasts:**
  - These are large, dark, multinucleated giant cells.
  - They have irregular, lobular, hyperchromatic nuclei and abundant `eosinophilic cytoplasm.
  - Immunohistochemically, [[Human chorionic gonadotropin]] (hCG) is strongly localized within the cytoplasm of these cells.
- **Absence of Villi:** Unlike a `hydatidiform mole`, true `chorionic villi` or `placental villi are **strictly absent**.
- **Atypia and Mitosis:** There is marked `cellular atypia, pronounced pleomorphism, and frequent, abnormal mitotic figures.
- **Background:** The stroma is virtually non-existent; the tumour cells directly invade `vascular channels, resulting in vast lakes of [[haemorrhage]] and coagulative [[Tissue Necrosis|necrosis]].

---

### Clinical Features and Tumour Markers

- **Vaginal Bleeding:** Patients usually present with irregular spotting of brown, bloody, foul-smelling fluid.
- **Metastatic Symptoms:** Since it spreads very early, presenting symptoms are often related to metastasis (e.g., haemoptysis or dyspnoea from lung deposits, neurological deficits from brain deposits).
- **Tumour Marker:** Blood and urine levels of `beta-hCG are markedly elevated, significantly higher than those seen in normal pregnancy or molar pregnancies. High hCG levels can also induce the formation of bilateral `thecal lutein cysts in the ovaries.

---

### Spread and Metastasis

The tumour has a striking predilection for early and aggressive `haematogenous spread due to the inherent angio-invasive nature of `trophoblastic cells`. Lymphatic spread is exceptionally rare.

> **Mnemonic for Metastatic Sites of Choriocarcinoma:**
> **"V**ery **B**ad **L**esions **L**ove **K**idneys"
>
> - **V**agina
> - **B**rain
> - **L**ungs (Most common site, classically forming `cannonball metastases)
> - **L**iver
> - **K**idneys
>   _(Note: Metastasis to these organs is widespread and rapid if left untreated)_

---

### Comparative Pathology: Gestational vs. Non-Gestational Choriocarcinoma

| Feature              | Gestational Choriocarcinoma                            | Non-gestational Choriocarcinoma                      |
| :------------------- | :----------------------------------------------------- | :--------------------------------------------------- |
| **Origin**           | Fetal `trophoblasts (paternal DNA present)             | Pluripotent `germ cells (maternal DNA only)          |
| **Preceding Event**  | Mole, abortion, or pregnancy                           | Nulliparous / No relation to pregnancy               |
| **Common Location**  | [[Uterus]] (Corpus)                                    | `Ovary` (or Testis)                                  |
| **Genetics**         | Contains paternal genes (acting as an allograft)       | Strictly contains patient's own genes                |
| **Chemosensitivity** | **Highly sensitive** to chemotherapy                   | **Highly resistant** (Poor response) to chemotherapy |
| **Prognosis**        | Excellent (nearly 100% cure rate even with metastasis) | Very poor                                            |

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
