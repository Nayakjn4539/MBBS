---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 588
---

# Tinea Versicolor

### Tinea Versicolor (Pityriasis Versicolor)

**Tinea versicolor**, also known as **[[pityriasis versicolor]]**, is a chronic and recurrent superficial mycosis that affects the outermost layer of the skin (stratum corneum). 

#### Etiology
*   **Causative Agent:** It is caused by the **lipophilic, yeast-like fungus** belonging to the genus *[[Malassezia Furfur|Malassezia]]*.
*   *Malassezia globosa* is the most common species implicated, followed by *Malassezia furfur*.
*   The organism is a part of the normal human anatomical flora, but it can act as an opportunistic pathogen under favorable conditions (e.g., hot, humid climates).

#### Clinical Manifestations
*   **Skin Lesions:** Presents as flat, round, **scaly patches** of **hypopigmentation** or **hyperpigmentation** on the skin.
*   **Site of Infection:** The lesions typically appear on areas rich in [[sebaceous glands]], such as the **upper trunk**, neck, chest, and upper arms.
*   **Symptoms:** The lesions are usually **non-inflammatory** and **non-pruritic** (painless and not itchy), though mild itching may occasionally be reported.
*   **Differential Diagnosis:** The lesions are often mistaken for [[vitiligo]]; however, vitiligo patches are smooth and *not scaly*.

#### Other Manifestations of *Malassezia*
Apart from tinea versicolor, *Malassezia* species are also associated with the following conditions:
*   **[[Seborrheic dermatitis]]:** Manifests as erythematous, pruritic, scaly lesions, commonly known as **dandruff** in adults and **cradle cap** in babies. It can be particularly severe in patients with advanced [[AIDS]].
*   **[[Atopic dermatitis]]**.
*   **[[Folliculitis]]** (infection of the hair follicle).
*   **Disseminated infection** (rare, usually seen in patients receiving intravenous lipid emulsions).

> [!warning] Diagram Alert
> Illustration showing the clinical presentation of hypopigmented macules on the upper trunk and the microscopic "spaghetti and meatballs" appearance of Malassezia furfur

#### Laboratory Diagnosis
Diagnosis is predominantly clinical, but laboratory tests can confirm the presence of the fungus.

*   **Specimen Collection:** Skin scrapings are collected from the scaly patches.
*   **Direct Microscopy ([[KOH mount]]):** 
    *   The skin scrapings are treated with **10% potassium hydroxide (KOH)** to dissolve the keratin.
    *   Under the microscope, it reveals a characteristic mixture of **budding yeast cells** and **short septate hyphae**. 
    *   This classical presentation is widely described as the **"spaghetti and meatballs appearance"**.
*   **Culture:**
    *   Because *Malassezia* is lipophilic, it requires lipid supplementation for growth.
    *   Specimens are inoculated onto **Sabouraud dextrose agar (SDA) with an olive oil overlay**.
    *   Incubation at 32–35°C for 5–7 days yields characteristic **"fried egg" colonies**.
*   **[[Wood's lamp examination]]:** When exposed to long-wave ultraviolet light (Wood's lamp), the scaly lesions emit a characteristic **golden yellow fluorescence**.
*   **Biochemical Test:** The organism yields a **positive [[Biochemical Tests for bacterial Identification#Urease Test|urease test]]**.

#### Treatment
The infection generally responds well to both topical and systemic antifungal agents.

*   **Topical Therapy:**
    *   Considered the first-line treatment for localized disease.
    *   Agents include **selenium sulfide shampoo**, **[[ketoconazole]] shampoo or cream**, **[[clotrimazole]]**, or **[[terbinafine]] cream**, usually applied for 2 weeks.
*   **Systemic Therapy:**
    *   Used for widespread, severe, or recalcitrant infections.
    *   **Oral [[fluconazole]]** is highly effective.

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
