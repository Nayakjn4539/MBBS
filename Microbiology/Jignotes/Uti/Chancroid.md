---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 598
---

# Chancroid

Chancroid (also known as **soft chancre**) is a highly contagious sexually transmitted disease (STD) characterized by painful genital ulcers and regional lymph node involvement. 

#### **Etiology**
*   **Causative Agent:** *[[Haemophilus ducreyi]]*.
*   **Microbiology:** It is a fastidious, gram-negative bacillus.
*   *Mnemonic:* You **"DO CRY"** with *H. **ducreyi*** because the ulcers and lymph nodes are extremely **painful**!

#### **Clinical Manifestations**
The clinical presentation of chancroid is distinct and typically localized to the genital region:
*   **Incubation Period:** Averages between 4 to 7 days.
*   **Genital Ulcers:** Presents as single or multiple **painful**, non-indurated (soft), and irregular genital ulcers. The ulcerations bleed easily when touched, and there is typically no inflammation of the surrounding skin.
*   **Lymphadenopathy:** Patients frequently develop enlarged, tender inguinal lymph nodes which often suppurate and form a painful bubo.
*   **Immunity:** There is no immunity following the infection, though hypersensitivity may develop.

#### **Pathogenesis and Morphology**
*   *Haemophilus ducreyi* requires only the X factor (hemin) for its growth and lacks the requirement for the V factor.
*   Under microscopic examination, the organisms arrange themselves in a highly characteristic **"school of fish" appearance**.

> [!warning] Diagram Alert
> Microscopic "school of fish" appearance of Haemophilus ducreyi and clinical presentation of a painful soft chancre with an inguinal bubo

#### **Laboratory Diagnosis**
*   **Microscopy:** Gram stain of the ulcer exudate reveals the typical **school of fish** arrangement of the bacilli.
*   **Culture Methods:** Isolation is challenging due to the fastidious nature of the organism.
    *   **Growth Conditions:** Requires an enriched environment with 10% CO2, high humidity, and incubation at 35°C for 2 to 8 days.
    *   **Colony Morphology:** Colonies are small (1-2 mm), grey, and translucent.
*   **Biochemical Reactions:** The organism is biochemically inert. A presumptive diagnosis can be made by observing bacterial growth exclusively surrounding an X disk on culture media.
*   **Serology/Agglutination:** *Haemophilus ducreyi* is antigenically homogeneous; cultures can be confirmed using a slide agglutination test with specific antisera.
*   **Molecular Methods:** A multiplex [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) assay is highly useful for the simultaneous detection of common agents causing genital ulcers, differentiating *Haemophilus ducreyi* from *[[Treponema pallidum]]* (Syphilis) and *[[Herpes simplex virus]]* (Genital herpes).

#### **Differential Diagnosis of Genital Ulcers**
It is critical to differentiate chancroid from other STDs presenting with genital lesions.

| Feature | Chancroid (*H. ducreyi*) | Syphilis (*T. pallidum*) | Genital Herpes (*HSV*) |
| :--- | :--- | :--- | :--- |
| **Ulcer Characteristics** | **Painful**, irregular, bleeds easily, soft | **Painless**, indurated (hard), single | **Painful**, multiple vesicles/ulcers |
| **Lymphadenopathy** | **Painful bubo** (suppurative) | Painless, moderate swelling (no bubo) | Painful |
| **Incubation Period** | 4 - 7 days | 9 - 90 days | 2 - 7 days |

*(Data derived from clinical comparisons of sexually transmitted diseases)*

#### **Treatment**
*   **Drug of Choice:** Oral [[Azithromycin]] is highly effective and widely used as the primary treatment for chancroid.
*   Both or all sexual partners should be treated simultaneously to prevent reinfection and further transmission.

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
