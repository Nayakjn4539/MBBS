---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 128
---

# Candidiasis-Vulvovaginal

### Vulvovaginal Candidiasis

#### Etiology and Pathogenesis
Vulvovaginal candidiasis is a common superficial fungal infection primarily caused by **[[Candida albicans]]**, a dimorphic fungus that exists in both yeast and filamentous forms. It is normally found as a harmless commensal organism in the vaginal tract of up to 25% of normal, healthy women. However, under specific conditions that alter the local environment or host immunity, this commensal can overgrow and become a significant pathogen.

#### Predisposing Factors
The overgrowth of Candida albicans is strongly linked to several physiological, acquired, and local triggers.

**Mnemonic: MAD COP**
*   **M**oisture and Maceration (prolonged occlusion or increased humidity)
*   **A**ntibiotics (systemic broad-spectrum antibiotics, which alter normal vaginal flora)
*   **D**iabetes mellitus (overgrowth is directly related to the degree of [[Diabetes Mellitus|hyperglycemia]])
*   **C**ontraceptives ([[oral contraceptives]])
*   **O**besity (friction and maceration in skin folds encourage fungal growth)
*   **P**regnancy (as well as premenstrual and postnatal periods)

*Note: Immune suppression (such as in [[HIV  AIDS|HIV infection]] or following [[immunosuppressive therapy]]) is a major trigger for recurrent or severe presentations.*

#### Clinical Features
Patients with vulvovaginal candidiasis present with a classic constellation of symptoms and signs localized to the [[vulva]], [[vagina]], and surrounding structures.

**Symptoms:**
*   Intense pruritus (itching) of the vulva and vagina
*   Dysuria (painful urination)
*   [[Dyspareunia]] (painful sexual intercourse)
*   Vaginal discharge that is typically thick, white, and curdy (often described as "cheese-like secretions")

**Signs:**
*   **Vulva and [[Perineum]]:** Edematous, erythematous, moist, and macerated.
*   **Vaginal mucosa:** Erythematous walls studded with whitish plaques.
*   **Cervix:** May appear hyperemic, swollen, and eroded, occasionally featuring small vesicles on its surface.

*Associated findings in male partners:* Uncircumcised sexual partners may concurrently develop candidal balanitis or balanoposthitis following exposure.

#### Investigations and Diagnosis
The diagnosis is typically established by correlating clinical symptoms with laboratory confirmation.

*   **[[KOH Mount|Potassium hydroxide mount]] (KOH Mount):** The most essential bedside test. Microscopic examination of the vaginal discharge or mucosal scrapings treated with 10-20% KOH demonstrates budding yeast cells and pseudohyphae (which tend to have a vertical orientation).
*   **Gram stain:** Reveals dense, gram-positive, ovoid bodies measuring 2–5 µm.
*   **Fungal culture:** Utilizing Sabouraud glucose agar, which yields creamy, grayish, moist colonies in about 4 days. If inoculated into cornmeal agar, characteristic thick-walled, round chlamydospores are produced.
*   **Systemic screening:** It is universally recommended to rule out underlying diabetes mellitus in all patients presenting with this infection. 

> [!warning] Diagram Alert
> A microscopic view of a KOH mount showing the classic appearance of Candida albicans, featuring round budding yeast cells intermingled with elongated, sausage-shaped pseudohyphae.

#### Management and Treatment
Treatment relies on eliminating predisposing factors and utilizing targeted antifungal therapy.

**General Measures:**
*   Identify and manage underlying conditions (e.g., achieve strict glycemic control in diabetes mellitus).
*   Discontinue unnecessary broad-spectrum antibiotics or immunosuppressive agents if clinically feasible.
*   Advise the patient to keep the intertriginous areas and genital region dry.
*   Treatment of sexual partners is not universally recommended but may be considered in cases of **recurrent [[Vulvovahinitis#Vulvovaginitis|vulvovaginitis]]** or if the partner exhibits symptoms of candidal balanitis.

**Pharmacological Therapy:**
Therapy is broadly divided into topical and systemic options based on the severity and recurrence of the condition.

| Route of Administration | Pharmacological Agent | Dosage and Duration |
| :--- | :--- | :--- |
| **Topical (Intravaginal)** | [[Clotrimazole]] (1% cream or vaginal tablets) | 100 mg vaginal tablet daily for 6 to 7 days, OR cream applied intravaginally for 1-2 weeks. |
| | [[Miconazole]] (2% gel/cream) | Applied intravaginally at bedtime for 7 to 14 days. |
| | [[Ciclopirox olamine]] (1% cream) | 5 mg inserted in the vagina at bedtime with applicator for 12 to 14 days. |
| | [[Nystatin]] | Vaginal tablets (100,000 IU/g) used for 1-2 weeks. |
| **Systemic (Oral)** | [[Fluconazole]] | **Acute:** 150 mg single oral dose.<br>**Recurrent:** 150 mg once weekly for 6 weeks. |
| | [[Itraconazole]] | 400 mg single oral dose. |
| | [[Ketoconazole]] | 200 mg twice a day for 5 days (reserved for recalcitrant cases). |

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
