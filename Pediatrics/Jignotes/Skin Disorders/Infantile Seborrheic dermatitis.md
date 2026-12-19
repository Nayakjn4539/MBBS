---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 512
---

# Infantile Seborrheic dermatitis

### Etiology and Pathogenesis

Infantile seborrheic dermatitis is a benign, self-limiting inflammatory skin disease that preferentially affects sebum-rich areas of the body. 

*   **Causative Organism**: The pathogenesis is strongly linked to infection with the yeast **[[Malassezia furfur]]**. 
*   **Mechanism**: The yeast expresses lipases that act on sebum, leading to the release of inflammatory fatty acids. Furthermore, the organism activates the alternative complement pathway, resulting in the characteristic [[inflammation]] and scaling.
*   **Age of Onset**: It typically presents very early in infancy, usually within the first 3 to 4 weeks of life and generally resolves by 12 weeks.
*   **Systemic Associations**: While usually benign, exceptionally severe and widespread cases should raise the suspicion of [[HIV  AIDS|HIV infection]], as unchecked proliferation of the yeast occurs in immunocompromised states.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of infantile seborrheic dermatitis starting from Malassezia furfur proliferation in sebum-rich areas, lipase production, release of inflammatory fatty acids, and subsequent skin inflammation

### Clinical Features

The hallmark of the disease is the presence of an erythematous rash with overlying yellowish, greasy scales. Despite the florid and sometimes alarming appearance of the rash, a key clinical pearl is that **the child is completely well, happy, and in no discomfort** (notably lacking the severe pruritus seen in eczema).

**Sites of Involvement**:
*   **Scalp**: This is the most common site. It presents as thick, yellow, greasy scales and crusts adherent to the scalp, classically known as **cradle cap**.
*   **Face**: Lesions often involve the nasolabial folds, malar eminences, and the inner aspects of the eyebrows. Eyelid involvement ([[blepharitis]]) can also occur and be troublesome.
*   **Ears**: The skin around the ears may ooze, crust, and swell.
*   **Trunk**: Well-demarcated scaly red patches can be seen on the central chest and between the shoulder blades.
*   **Flexures**: Flexural involvement is highly characteristic, prominently affecting moist skin folds such as the axillae, abdominal flexures, and the groin/napkin area.

> **Mnemonic: SCALES**
> **S**ebum-rich areas affected (Scalp, face, flexures)
> **C**radle cap is the classic presentation
> **A**symptomatic (child is happy, not itchy)
> **L**ipases from *Malassezia furfur* drive the pathology
> **E**rythematous base with yellow, greasy crusts
> **S**elf-limiting (usually resolves by 3 months)

### Differential Diagnosis

It is critical to distinguish infantile seborrheic dermatitis from other pediatric dermatoses, as the prognosis and treatments differ significantly.

| Feature | Infantile Seborrheic Dermatitis | Atopic Eczema | [[Langerhans Cell Histiocytosis]] (Letterer-Siwe disease) |
| :--- | :--- | :--- | :--- |
| **Onset** | First 4 weeks to 3 months | Usually after 3 months | Peak onset < 2 years |
| **Pruritus/Comfort** | **Absent**; baby is happy and comfortable | **Severe**; baby is irritable, poor sleep | Variable |
| **Scalp Appearance** | Yellow, greasy scales (cradle cap) | Dry, red, scaly, excoriated | Intractable, scaly, crusted, hemorrhagic/purpuric papules |
| **Flexural Involvement** | Common (groin, axillae prominently involved) | Usually spared in infants (typically affects face/extensors first) | Can involve flexures, but lesions are often purpuric |
| **Systemic Signs** | None | None (child is otherwise well) | [[Fever]], [[Definition and Classification of Anemia\|anemia]], [[Chronic Liver Disease\|hepatosplenomegaly]], lymphadenopathy |

### Management and Treatment

Since infantile seborrheic dermatitis is usually a benign and self-limiting condition, management is conservative and aimed at symptom control and gentle removal of crusts.

**General Skin and Scalp Care**:
*   **Cradle Cap Management**: The thick crusts on the scalp can be softened by bathing or massaging with olive oil or other mild [[emollients]] before gentle removal.
*   **Cleansing**: Regular washing with mild, non-irritating baby cleansers.

**Pharmacological Therapy**:
*   **Medicated Shampoos**: For the scalp, the use of **2% ketoconazole shampoo** or other antifungal shampoos is highly effective in clearing the yeast.
*   **Topical Creams for Skin Involvement**: 
    *   A combination of a mild **topical corticosteroid** (like 1% [[hydrocortisone]]) and an **antifungal cream** (like [[clotrimazole]]) can be applied to affected skin and flexures.
    *   **Topical immunomodulators**: Agents such as **pimecrolimus** or **[[tacrolimus]]** can also be utilized to hasten subsidence without the side effects of prolonged steroid use.
*   **Systemic Therapy**: Rarely required in infants unless the disease is exceptionally severe or refractory, in which case a course of oral **[[itraconazole]]** may be evaluated by a specialist.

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
