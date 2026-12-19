---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 804
---

# Endometrioid Endometrial Carcinoma

### Epidemiology and Clinical Presentation

Endometrial carcinoma is recognized as the most common invasive carcinoma of the `female genital tract. `Endometrioid endometrial carcinoma (also known as Type I endometrial carcinoma) is the most frequent histological subtype.

- **Age of Onset:** It typically affects perimenopausal and postmenopausal women, with a peak incidence between 55 and 65 years of age.
- **Clinical Features:** Patients classically present early in the disease course with abnormal `uterine bleeding, especially postmenopausal bleeding, and occasionally `leucorrhoea.

### Aetiology and Risk Factors

The development of `Type I endometrial carcinoma` is heavily driven by prolonged, unopposed oestrogen stimulation.

- **Major Risk Factors:** Include `obesity, `nulliparity, [[Systemic hypertension|hypertension]], and [[diabetes mellitus]].
- **Precursor Lesion:** It typically arises from a well-established precursor lesion known as [[endometrial hyperplasia]], particularly `atypical hyperplasia.

_Mnemonic to remember risk factors for Type I Endometrial Carcinoma:_
**HONDA**

- **H**ypertension / **H**yperplasia (Atypical)
- **O**besity
- **N**ulliparity
- **D**iabetes mellitus
- **A**ge (55-65 years) / **A**no-ovulatory cycles (Unopposed oestrogen)

### Molecular Genetics and Pathogenesis

The progression from normal `endometrium to `carcinoma involves a distinct sequence of genetic alterations.

- **Gene Mutations:** The most common early mutations occur in the `PTEN gene, an important tumour suppressor. Other frequently mutated genes include `ARID1A (a chromatin regulator), `PIK3CA, `KRAS, FGF2 (a growth factor), and `CTNNB1 (involved in Wnt signalling).
- **DNA Repair Defects:** `Microsatellite instability resulting from abnormalities in mismatch repair genes (such as `MLH1) plays a significant role in the pathogenesis.

> [!warning] Diagram Alert
> flowchart showing the evolution of type 1 endometrial carcinoma starting from proliferative endometrium to hyperplasia without atypia to atypical hyperplasia and finally to grade 1 endometrioid carcinoma with corresponding genetic mutations like pten arid1a and kras at each step

### Morphology

#### Gross Pathology

- The tumour can present as an exophytic, polypoid mass projecting into the `uterine cavity or as a diffuse [[infiltrative growth]] extending into the underlying `myometrium.
- Areas of [[haemorrhage]] and [[Tissue Necrosis|necrosis]] are extremely common, frequently transforming the `endometrial lining into a shaggy, tan-coloured, friable surface.

#### Microscopic Pathology

- The hallmark is a well-differentiated [[adenocarcinoma]] that forms distinct glandular structures resembling the normal `endometrial epithelium.
- The neoplastic glands are characteristically closely packed or "back-to-back", leaving little to no intervening `stroma.
- The epithelial cells lining these glands exhibit marked `cytologic atypia, loss of polarity, and increased mitotic activity.
- Foci of `squamous metaplasia can occasionally be found within the glandular epithelium, a pattern historically referred to as `adenoacanthoma.

### Comparison of Type I and Type II Endometrial Carcinoma

`Type I endometrial carcinoma` (Endometrioid) must be distinguished from Type II endometrial carcinoma (Serous), as they differ drastically in origin, genetics, and clinical behaviour.

| Feature                | Type I (Endometrioid)                                                           | Type II (Serous)                                                    |
| :--------------------- | :------------------------------------------------------------------------------ | :------------------------------------------------------------------ |
| **Age Group**          | 55–65 years                                                                     | 65–75 years                                                         |
| **Clinical Setting**   | Unopposed oestrogen, `obesity`, `hypertension`, [[Diabetes Mellitus\|diabetes]] | Endometrial atrophy, thin physique                              |
| **Precursor Lesion**   | `Endometrial hyperplasia`                                                       | Atrophic endometrium, Endometrial intraepithelial carcinoma |
| **Molecular Genetics** | Mutations in `PTEN, `ARID1A`, `KRAS`, `CTNNB1`, `microsatellite instability`    | Mutations in `TP53 and `PIK3CA`                                     |
| **Biologic Behaviour** | Low-grade malignancy; favourable prognosis                                      | Highly aggressive; poor prognosis                                   |
| **Mode of Spread**     | Spreads mainly via `lymphatics                                                  | Intraperitoneal and `lymphatic spread is common                     |

### Clinical Staging (FIGO Classification)

The International Federation of Gynaecology and Obstetrics (FIGO) clinical staging system dictates the prognosis and therapeutic approach.

| Stage          | Extent of Tumour Spread                                                                                   |
| :------------- | :-------------------------------------------------------------------------------------------------------- |
| **Stage IA**   | Tumour is strictly limited to the `endometrium`.                                                          |
| **Stage IB**   | Tumour invasion extends to less than one-half of the `myometrium`.                                        |
| **Stage IC**   | Tumour invasion extends to more than one-half of the `myometrium`.                                        |
| **Stage IIA**  | Involvement of the `endocervical glands only.                                                             |
| **Stage IIB**  | Tumour invades the `cervical stroma.                                                                      |
| **Stage IIIA** | Tumour invades the `serosa and/or `adnexa, and/or yields positive `peritoneal cytology.                   |
| **Stage IIIB** | Metastases to the pelvic and/or para-aortic lymph nodes.                                              |
| **Stage IVA**  | Tumour directly invades the mucosa of the [[urinary bladder]] and/or `bowel.                              |
| **Stage IVB**  | Distant `metastases, including spread to intra-abdominal lymph nodes and/or inguinal lymph nodes. |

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
