---
status: pending
tags: []
subject: Gynaecology
topic: Sexually Transmitted Diseases
up: 232
---

# Lymphogranuloma Venereum (LGV)

### Definition and Etiology
Lymphogranuloma Venereum is a chronic, invasive systemic sexually transmitted infection (STI) caused by specific serovars of the bacterium *[[Chlamydia trachomatis]]*. It primarily affects the lymphatic system and lymph nodes.

*   **Causative Organism:** *Chlamydia trachomatis*,
*   **Specific Serotypes:** L1, L2, and L3 immunotypes.
*   **Incubation Period:** Variable, typically **3 days to 6 weeks**.

### Pathogenesis and Transmission
*   **Mode of Transmission:** Sexual contact (vaginal, anal, or oral).
*   **Risk Factors:** It is associated with an increased risk of [[HIV  AIDS|HIV infection]] acquisition and transmission.
*   **Pathophysiology:** The bacteria enter through breaks in the skin or mucous membranes, travel via lymphatics to regional lymph nodes, causing a lymphoproliferative reaction, necrosis, and abscess formation.

### Clinical Stages
The disease progresses through three distinct stages if left untreated.

#### 1. Primary Stage (Genital Lesion)
*   **Lesion:** Often goes unnoticed by the patient.
*   **Characteristics:** Presents as a **transient**, small, **painless** papule, vesicle, or ulcer at the site of inoculation.
*   **Site:**
    *   **Males:** Coronal sulcus, prepuce, glans.
    *   **Females:** Posterior vaginal wall, cervix, vulva.
*   **Healing:** Usually heals rapidly without scarring.

#### 2. Secondary Stage (Inguinal Syndrome)
Occurs 2 to 6 weeks after the primary lesion. This is the most common clinical manifestation in men.
*   **Inguinal Lymphadenopathy:** Unilateral or bilateral enlargement of inguinal lymph nodes.
*   **Buboes:** The nodes become tender, matted together, and fluctuant, forming buboes (painful abscesses).
*   **Groove Sign (Sign of Greenblatt):** Enlargement of both the inguinal and femoral lymph nodes, separated by the **Poupart's ligament** (inguinal ligament), creating a characteristic linear depression or "groove" between the nodal masses.
*   **Systemic Symptoms:** Fever, malaise, headache, and myalgia may accompany lymphadenopathy.

> [!warning] Diagram Alert
> image showing the Groove Sign in the inguinal region, depicting enlarged lymph nodes above and below the inguinal ligament

#### 3. Tertiary Stage (Genito-anorectal Syndrome)
More common in women due to lymphatic drainage from the vagina and cervix to the perirectal and deep pelvic lymph nodes.
*   **Esthiomene:** A chronic, ulcerative, hypertrophic condition of the vulva caused by lymphatic obstruction and edema. It presents as massive enlargement and ulceration of the labia (vulvar elephantiasis).
*   **Anorectal Strictures:** Chronic inflammation leads to fibrosis, causing rectal strictures, pain, constipation, and tenesmus.
*   **Fistulas:** Rectovaginal or anal fistulas may develop.

### Differential Diagnosis of Genital Ulcers
LGV must be differentiated from other causes of genital ulcers:
*   **[[Syphilis]] (Chancre):** Painless, hard, indurated ulcer.
*   **[[Chancroid]]:** Painful, soft ulcer with undermined edges and painful buboes.
*   **[[Genital Herpes]]:** Multiple painful vesicles/ulcers on an erythematous base.
*   **[[Granuloma Inguinale]] (Donovanosis):** Beefy red, painless ulcer that bleeds easily, with no lymphadenopathy.

### Diagnosis
*   **Clinical Diagnosis:** Based on the presence of a genital ulcer, inguinal buboes, or the characteristic **Groove sign**.
*   **Nucleic Acid Amplification Tests (NAATs):** The preferred diagnostic method for *C. trachomatis*. Genotyping can differentiate LGV strains from non-LGV strains.
*   **Serology:** Complement fixation test (titers > 1:64 support diagnosis).
*   **Culture:** Isolation of *Chlamydia* from the ulcer or lymph node aspirate (difficult and low sensitivity).
*   **Biopsy:** May be required in chronic cases to rule out malignancy (Squamous Cell Carcinoma).

### Management
Treatment aims to cure the infection and prevent tissue damage. Sexual partners should also be evaluated and treated.

#### Pharmacological Therapy
The duration of treatment is longer than for uncomplicated chlamydial infections.

| Drug Class | Regimen | Notes |
| :--- | :--- | :--- |
| **Drug of Choice** | **[[Doxycycline]]** 100 mg orally BD for **21 days** | Contraindicated in pregnancy, |
| **Alternative** | **[[Erythromycin]]** base 500 mg orally QID for **21 days** | Safe in pregnancy |
| **Alternative** | **[[Azithromycin]]** 1 g orally once weekly for 3 weeks | Used if compliance is an issue (clinical data limited) |

*(Note: Treatment guidelines may vary; standard duration for LGV is generally 3 weeks/21 days)*

#### Surgical Management
*   **Aspiration:** Fluctuant buboes may be aspirated with a wide-bore needle through healthy skin to prevent rupture and sinus formation. **Incision and drainage should be avoided** as it delays healing.
*   **Strictures/Fistulas:** Late complications like rectal strictures or fistulas may require surgical correction (e.g., colostomy or repair) after the active infection is controlled.

### Mnemonic
**L-G-V**
*   **L**: **L**ymphadenopathy (Painful) / **L**1-L3 Serovars
*   **G**: **G**roove Sign (Pathognomonic)
*   **V**: **V**ariable Incubation (3 days to 6 weeks) / **V**ery long treatment (21 days)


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
