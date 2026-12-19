---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 146
---


# Abnormal Vaginal Discharge in Pregnancy

### 1. Overview and Physiological Discharge
Increased vaginal discharge is a very common presentation during pregnancy and can be either physiological or pathological. 

*   **Pathophysiology of Normal Discharge:** Pregnant women commonly develop an increased vaginal discharge known as leukorrhea. This is primarily driven by hyperestrogenemia, which stimulates increased mucus secretion from the cervical glands. 
*   **Clinical Characteristics:** Physiological discharge is typically mucoid, non-irritant, and lacks a foul odor. 
*   **Management:** Reassurance to the patient and advice regarding proper local cleanliness and genital hygiene are generally all that is required for physiological leukorrhea.

> [!warning] Diagram Alert
> Flowchart detailing the clinical evaluation of vaginal discharge in pregnancy, branching into physiological leukorrhea versus pathological vaginitis, with corresponding diagnostic criteria and treatments

---

### 2. Pathological Vaginal Discharge
When the discharge deviates from the normal mucoid consistency, develops an odor, or is accompanied by symptoms like pruritus or dysuria, it indicates a pathological state. This is often due to vulvovaginal infection. The most common pathological causes during pregnancy include [[bacterial vaginosis]], [[candidiasis]], and [[trichomoniasis]]. 

#### 2.1 Bacterial Vaginosis (BV)
Bacterial vaginosis is a maldistribution of the normal vaginal flora, characterized by a decrease in protective lactobacilli and an overgrowth of anaerobic bacteria (e.g., *[[Gardnerella vaginalis]]*, *Mobiluncus*, *Bacteroides*).
*   **Clinical Presentation:** Patients typically present with a thin, white or grayish homogeneous vaginal discharge. It adheres to the vaginal walls and has a characteristic foul, "fishy" amine odor. There is usually an absence of severe erythema or mucosal inflammation.
*   **Diagnostic Criteria:** Diagnosis is confirmed by meeting clinical parameters (such as a vaginal pH > 4.5, positive whiff test upon the addition of KOH, and the presence of clue cells on a wet smear).
*   **Obstetric Complications:** In pregnancy, bacterial vaginosis is heavily associated with severe complications including preterm birth, early and late miscarriage, low birthweight, prelabor rupture of membranes (PROM), and increased neonatal morbidity. It also increases the risk for [[pelvic inflammatory disease]] (PID) and postabortal infections.
*   **Management in Pregnancy:** Treatment is generally reserved for symptomatic women; routine screening is not recommended. 
    *   *First-line therapy:* Oral [[metronidazole]] (500 mg twice daily for 7 days OR 250 mg three times daily for 7 days).
    *   *Alternative:* Oral [[clindamycin]] (300 mg twice daily for 7 days).

#### 2.2 Trichomonal Vaginitis
Caused by the motile, flagellated protozoan *[[Trichomonas vaginalis]]*, this is a highly contagious sexually transmitted disease.
*   **Clinical Presentation:** Characterized by a yellow or greenish, frothy, and malodorous vaginal discharge. Patients frequently report severe pruritus, dysuria, and soreness of the [[vulva]] and perineum.
*   **Signs:** The [[vagina]] is usually inflamed and edematous, presenting with a classic **strawberry vagina** appearance. 
*   **Diagnosis:** Confirmed via a saline preparation of the discharge, which reveals the motile flagellated organisms.
*   **Obstetric Complications:** Associated with prelabor rupture of membranes (PROM) and [[preterm labor]].
*   **Management in Pregnancy:** 
    *   Vaginal application of metronidazole or [[miconazole]] can be used. 
    *   The treatment of choice is oral metronidazole, strictly given *after* the first trimester of pregnancy.

#### 2.3 Vulvovaginal Candidiasis
Caused primarily by *Candida* species, this fungal infection thrives in the glycogen-rich vaginal environment promoted by elevated pregnancy hormones.
*   **Clinical Presentation:** Discharge is typically thick, white, and curdy (cottage-cheese-like) without any foul odor. 
*   **Signs & Symptoms:** Intense pruritus, dysuria, and severe erythema of the vaginal and vulvar mucosa are highly characteristic.
*   **Management in Pregnancy:**
    *   *1st Trimester:* Nystatin vaginal tablets.
    *   *2nd Trimester onwards:* Topical azole antifungals (e.g., miconazole). 

---

### 3. Summary Tables and Mnemonics

#### Distinguishing Features of Vaginitis in Pregnancy

| **Feature** | **Bacterial Vaginosis** | **Trichomoniasis** | **Candidiasis** |
| :--- | :--- | :--- | :--- |
| **Discharge Characteristics** | Thin, white/gray, homogeneous | Yellow/green, frothy | Thick, curdy (cottage-cheese) |
| **Odor** | Foul, "fishy" (positive Whiff test) | Foul odor | No odor |
| **Associated Symptoms** | Mild or no irritation | Pruritus, dysuria | Severe pruritus, dysuria |
| **Key Clinical Signs** | No significant erythema | "Strawberry vagina" | Severe erythema (++) |
| **Microscopic Findings** | Clue cells | Flagellated motile organisms | Fungal hyphae/spores |

**Mnemonic to remember Vaginitis discharges:**
*   **B**acterial Vaginosis: **B**ad fishy odor, **B**arely red (no erythema).
*   **T**richomonas: **T**errible strawberry spots, **T**urns green/yellow.
*   **C**andida: **C**ottage **C**heese, **C**razy itching (pruritus).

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
