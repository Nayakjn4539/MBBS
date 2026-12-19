---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vagina
up: 213
---

# Trichomonal Vaginitis

**Trichomonal vaginitis** (Trichomoniasis) is a common sexually transmitted infection caused by a flagellated protozoan parasite. It primarily affects the [[vagina]], cervix, and [[urethra]] in females.

#### Etiology and Pathogenesis
*   **Causative Agent:** [[Trichomonas vaginalis]]. It is a pear-shaped, motile protozoan with four anterior flagella and an undulating membrane that aids in movement.
*   **Transmission:** It is a highly contagious **sexually transmitted infection (STI)**. Transmission occurs through sexual contact with an infected partner.
*   **Pathogenesis:** The organism attaches to the squamous epithelium of the urogenital tract, causing direct damage and inducing an inflammatory response. It can coexist with other STIs, particularly [[Bacterial Vaginosis]].

#### Clinical Features
Many women may be asymptomatic, but when symptoms occur, they can range from mild irritation to severe inflammation.

**Symptoms:**
*   **Vaginal Discharge:** Sudden onset of profuse, offensive discharge is the hallmark. It is characteristically described as:
    *   **Yellowish-green** in color.
    *   **Frothy** or bubbly in nature (due to gas production).
    *   **Foul-smelling** (malodorous).
*   **Pruritus Vulvae:** Intense itching and irritation of the vulva and surrounding skin.
*   **Dysuria:** Pain or burning sensation during urination (often external dysuria as urine touches inflamed tissues).
*   **Dyspareunia:** Pain during sexual intercourse.
*   **Lower Abdominal Pain:** Occasionally reported.

**Signs:**
*   **Vulvitis:** The vulva may appear erythematous (red), edematous, and excoriated due to scratching.
*   **Vaginitis:** The vaginal walls are inflamed and red.
*   **"Strawberry Vagina" (Colpitis Macularis):** A specific sign seen on speculum examination. It appears as multiple small, punctate hemorrhagic spots (red spots) on the vaginal walls and the **portio vaginalis** of the cervix.
    *   > [!warning] Diagram Alert
> Speculum view of the cervix showing multiple small red pinpoint hemorrhages resembling the surface of a strawberry.
*   **Vaginal pH:** The pH is typically elevated (**> 4.5**), usually between 5.0 and 6.0.

#### Diagnosis
 Diagnosis is confirmed through microscopic examination and specific tests.

| **Diagnostic Method** | **Findings** |
| :--- | :--- |
| **Wet Mount Examination** (Saline preparation) | **Method of Choice.** A drop of vaginal discharge is mixed with normal saline and examined under a microscope. It reveals **motile, flagellated trichomonads** (jerky movement) and numerous leukocytes (WBCs). |
| **Whiff Test** | Often positive (amine-like/fishy odor) when 10% KOH is added to the discharge (similar to Bacterial Vaginosis). |
| **Pap Smear** | Can incidentally detect trichomonads, though less sensitive than other methods. |
| **Culture** | Considered the **Gold Standard** in difficult cases. Uses specific media like **Feinberg-Whittington media** or **Diamond’s media**. |
| **NAAT** | Nucleic Acid Amplification Tests are highly sensitive and specific but more expensive. |

> **Note:** On microscopy, *Trichomonas* is slightly larger than a WBC but smaller than an epithelial cell.

#### Complications
*   **Obstetric Complications:** In pregnant women, it is associated with adverse outcomes such as:
    *   Prelabor Rupture of Membranes (PROM).
    *   [[Preterm Labor]] and delivery.
    *   Low birth weight infants.
*   **HIV Transmission:** The inflammation caused by trichomoniasis increases the risk of acquiring and transmitting [[HIV  AIDS|HIV]].
*   **Post-hysterectomy:** Can cause cuff cellulitis.

#### Management
Treatment aims to eradicate the organism and prevent reinfection. **Simultaneous treatment of the sexual partner is mandatory** to prevent the "ping-pong" effect of reinfection.

**Pharmacological Therapy:**
*   **Drug of Choice:** [[Metronidazole]] or [[Tinidazole]] (Nitroimidazoles).

**Treatment Regimens:**
*   **Recommended Regimen:**
    *   **Metronidazole**: 2 grams orally in a **single dose**.
    *   **Tinidazole**: 2 grams orally in a **single dose**.
*   **Alternative Regimen:**
    *   **Metronidazole**: 400–500 mg orally twice daily for **7 days**.

**Treatment in Pregnancy:**
*   **Metronidazole** is safe and effective. The 2-gram single dose or the 7-day regimen can be used in the second and third trimesters. (Some guidelines allow use in the first trimester if symptomatic, but caution is often advised).

**Recurrent Infections:**
*   If initial treatment fails, re-treat with **Metronidazole 500 mg twice daily for 7 days**.
*   If infection persists, a high-dose regimen (e.g., **Tinidazole** or **Metronidazole** 2 g daily for 5 days) may be required.

**Patient Counseling:**
*   **Partner Treatment:** Treating the male partner is essential even if he is asymptomatic (as males are often carriers).
*   **Abstinence:** Avoid sexual intercourse until both partners have completed treatment and are symptom-free (usually for 1 week).
*   **Alcohol Avoidance:** Patients taking metronidazole should avoid alcohol during treatment and for 24-48 hours after (to avoid disulfiram-like reaction: nausea, vomiting, flushing).

#### Summary Table: Differential Diagnosis of Vaginitis

| Feature | **Trichomoniasis** | **Bacterial Vaginosis** | **[[Candidiasis]]** |
| :--- | :--- | :--- | :--- |
| **Discharge** | Yellow-green, frothy | Thin, grey-white, homogeneous | Thick, curdy white (cottage cheese) |
| **Odor** | Malodorous (Foul) | Fishy odor | None / Yeasty |
| **Pruritus** | Present (++) | Minimal / Absent | Severe (+++) |
| **Vaginal pH** | > 4.5 | > 4.5 | < 4.5 (Acidic) |
| **Microscopy** | Motile flagellated protozoa | **Clue Cells** | Hyphae and spores (with KOH) |
| **Specific Sign** | **Strawberry Vagina** | Positive Whiff Test | Erythema, Satellite lesions |,,,,,,,,,,,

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
