---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 111
---

# Lymphogranuloma Venereum

### Lymphogranuloma Venereum (LGV)

**Etiology and Epidemiology**
*   **Causative Agent:** **[[Chlamydia trachomatis]]** (specifically serovars L1, L2, and L3).
*   **Pathogenesis:** The organism exhibits a strong affinity (tropism) for the **genital lymphatics**.
*   **Incubation Period:** Ranges from 3 to 30 days.
*   **Demographics:** The highest incidence is observed in the 20 to 40-year-old age group. In the developed world, classic LGV in heterosexual men is uncommon, whereas anorectal LGV is increasingly seen among **[[HIV  AIDS\|MSM]]** (men who have sex with men). Asymptomatic female contacts who shed the organism from the **cervix** act as an important reservoir for the infection.

**Clinical Features (Stages of Infection)**

**1. Primary Stage**
*   Presents as a single, painless, and transient herpetiform **vesicle** or **[[Secondary Skin Lesions#Erosion|erosion]]**.
*   The lesion usually heals rapidly within a few days, often going completely unnoticed by the patient.
*   **Common Sites:** The **glans penis**, **prepuce**, **coronal sulcus**, or **meatus** in men; the **[[vulva]]**, **[[vagina]]**, or **cervix** in women. It may also occur in the **rectum** (especially in MSM) or as extragenital primary infections on the **fingers**, **lips**, or **[[tongue]]**.

**2. Secondary Stage (Inguinal Syndrome)**
*   Appears 10 to 50 days after initial inoculation and is characterized by suppurative **inguinal adenitis**.
*   Lymph node enlargement is unilateral in two-thirds of cases and bilateral in one-third.
*   **Groove sign of Greenblatt:** A classic clinical feature where the inflammatory swelling involves both the **inguinal lymph nodes** and **femoral lymph nodes**, which are separated by the **inguinal ligament**, creating a visible groove.
*   *Progression:* The matted **[[lymph nodes]]** form a **bubo** that eventually ruptures to form multiple discharging **sinuses** with undermined edges.
*   Often accompanied by constitutional symptoms such as **[[fever]]**, **malaise**, and **anorexia**.

> [!warning] Diagram Alert
> Illustration showing the Groove sign of Greenblatt with enlarged inguinal and femoral lymph nodes separated by the inguinal ligament

**3. Tertiary Stage (Complications)**
*   **Genital elephantiasis:** Results from the chronic destruction and blockage of **lymphatics** by the infection.
*   **Esthiomene:** The specific clinical term for **genital elephantiasis** combined with chronic, cicatrizing ulcerations in females.
*   **Genito-anorectal syndrome:** Involves hyperplastic and ulcerative changes in the **rectum** and anogenital mucosa, potentially leading to **strictures** and **[[fistulas]]**.

**Mnemonic to remember LGV features:**
*Remember the 3 **L**'s of LGV:*
*   **L** - **Chlamydia trachomatis** serovars **L**1, **L**2, **L**3
*   **L** - **L**ymph nodes predominantly involved (**bubo**)
*   **L** - **L**igament groove (**Groove sign of Greenblatt**)

**Histopathology**
*   Demonstrates an infectious **granuloma** characterized by the formation of characteristic **stellate abscesses**.
*   These abscesses possess an outer zone of **epithelioid cells** and a central necrotic core filled with the cellular debris of **[[lymphocytes]]** and **[[Functions of Blood|leukocytes]]**.
*   In lesions of long duration, **plasma cells** may also be present.

**Investigations and Diagnosis**
*   **Investigation of Choice:** **Nucleic acid amplification test** (NAAT) is the most specific and sensitive test available.
*   **Serology:**
    *   **Complement fixation test (CFT):** A titer of >1:64 is highly suggestive of the disease, and a titer >1:256 is considered diagnostic.
    *   **Microimmunofluorescence test:** A more specific serological test, though it is less readily available.
*   **Obsolete Tests:** The **Frei test** (an intradermal test) is no longer utilized.
*   *Note:* Non-specific laboratory findings may include **hypergammaglobulinemia** resulting in elevated total **serum proteins**.

**Differential Diagnosis of Genital Ulcers with Lymphadenopathy**

| Clinical Feature | Lymphogranuloma Venereum | [[Chancroid]] | [[Syphilis\|Primary Syphilis]] | [[Herpes Genitalis]] |
| :--- | :--- | :--- | :--- | :--- |
| **Ulcer Morphology** | Single, painless, transient, herpetiform | Multiple, painful, necrotic base, ragged edge, bleeds easily | Single, painless, clean-based, indurated (**hard chancre**) | Multiple, painful, grouped **vesicles** leading to polycyclic ulcers |
| **Lymph Node Involvement** | Multiple groups involved; **Groove sign**; ruptures into multiple **sinuses** | Unilateral **bubo**; ruptures to form a single ulcer at the mouth | Bilateral, small, shotty, rubbery, non-tender | Bilateral, enlarged, tender |
| **Causative Pathogen** | **Chlamydia trachomatis** | **[[Haemophilus ducreyi]]** | **[[Treponema pallidum]]** | **[[Herpes simplex virus]]** |

**Treatment and Management**
*   **First-line Medical Therapy:**
    *   **[[Doxycycline]]** 100 mg orally, twice daily for 21 days (3 weeks).
*   **Alternative Therapies:**
    *   **[[Erythromycin]]** 500 mg orally, four times daily (or 2 g daily) for 21 days.
    *   **[[Antibacterials that Cause misreading of m-RNA|Tetracycline]]** 500 mg orally, four times daily for 14 days.
*   **Management of the Inguinal Syndrome (Bubo):**
    *   Fluctuant **buboes** must be *aspirated* using a wide-bore needle. The needle should be inserted from above, through healthy, adjacent, normal skin to prevent spontaneous rupture and subsequent sinus formation.
    *   **Contraindicated:** Surgical incision and drainage should *not* be performed.
    *   Supportive care includes hot fomentation and **NSAIDs** (e.g., **[[ibuprofen]]**, **[[paracetamol]]**) to relieve pain.
*   **Partner Management:** Sexual partners who have had contact with the patient within the prior 30 days must be identified, evaluated, and treated.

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
