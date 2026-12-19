---
status: pending
tags: []
subject: Gynaecology
topic: Sexually Transmitted Diseases
up: 228
---

# Scabies

**Scabies** is a highly contagious ectoparasitic infestation of the skin caused by the mite Sarcoptes scabiei var. *hominis*. While it can be transmitted through non-sexual contact, it is frequently categorized under Sexually Transmitted Diseases (STDs) in adults due to transmission via close body contact.

#### Etiology and Pathogenesis
*   **Causative Agent:** Sarcoptes scabiei.
*   **Mechanism:** The female mite burrows into the *stratum corneum* of the epidermis to lay eggs.
*   **Incubation Period:**
    *   **Primary infection:** Symptoms usually take **3 to 6 weeks** to appear (time required to develop a hypersensitivity reaction to mite antigens).
    *   **Re-infection:** Symptoms appear within **1 to 3 days** (due to prior sensitization).

#### Modes of Transmission
1.  **Direct Contact:** Prolonged skin-to-skin contact is the primary mode. In young adults, sexual contact is a very common route.
2.  **Fomites:** Transmission via contaminated bedding, clothing, or towels is less common but possible, especially with crusted scabies (Norwegian scabies).

#### Clinical Features
**Symptoms**
*   **Intense Pruritus:** This is the hallmark symptom. It is characteristically **worse at night** due to increased mite activity with body warmth.
*   **Family History:** History of similar itching in family members or sexual partners is highly suggestive.

**Signs**
*   **Burrows:** Pathognomonic linear or S-shaped ridges (greyish or skin-colored), few millimeters in length.
*   **Rash:** Polymorphic eruption consisting of erythematous papules, vesicles, or pustules (often due to scratching and secondary bacterial infection).
*   **Nodules:** Reddish-brown pruritic nodules (granulomatous response to dead mites), often found on the genitalia and axillae.

**Distribution of Lesions**
The lesions typically spare the face and scalp in adults (except in infants). Common sites include:
*   **Web spaces of fingers** (Interdigital spaces)
*   Flexor aspects of the wrists
*   Axillae (anterior folds)
*   **Genitalia:** Shaft of the penis and scrotum in men; vulva and nipples in women.
*   Buttocks and waistline.

> [!warning] Diagram Alert
> anatomical distribution of scabies lesions highlighting finger webs, wrists, axilla, and genital region

#### Diagnosis
1.  **Clinical:** Based on the characteristic history of nocturnal itching and distribution of lesions.
2.  **Microscopy:** Definitive diagnosis involves demonstrating the mite, ova, or fecal pellets (scybala) from skin scrapings of a burrow (mounted in 10% KOH or mineral oil).
3.  **Dermatoscopy:** Can visualize the mite (sometimes called the "delta wing" sign).

#### Management and Treatment

Treatment involves the application of scabicides. It is crucial to treat the patient and **all close contacts/sexual partners simultaneously**, even if they are asymptomatic.

**General Measures**
*   **Decontamination:** Bedding, clothing, and towels used in the last 3 days should be machine washed in hot water or dry-cleaned. Items that cannot be washed should be sealed in a plastic bag for 72 hours (mites cannot survive off the host for >3 days).
*   **Nail trimming:** To minimize excoriation and bacterial superinfection.

**Pharmacotherapy**

| Drug | Application/Dosage | Remarks |
| :--- | :--- | :--- |
| **[[Permethrin]] 5% Cream** | Apply neck down to toes; wash off after 8–14 hours. | **Drug of Choice (DOC).** Safe in pregnancy and lactation. |
| **[[Lindane]] 1% Lotion** | Apply neck down; wash off after 8 hours. | **Neurotoxic.** Contraindicated in pregnancy, lactation, and children < 2 years (risk of seizures). |
| **[[Crotamiton]] 10%** | Applied nightly for 2 consecutive nights. | Less effective than permethrin but antipruritic. Safe in pregnancy. |
| **[[Ivermectin]]** | Oral dose: 200 µg/kg. Repeat in 14 days. | Useful for institutional outbreaks or crusted scabies. **Contraindicated in pregnancy.** |
| **Precipitated Sulfur (5-10%)** | Applied nightly for 3 nights. | Safe for infants < 2 months and pregnant women. Messy and odorous. |

**Treatment in Specific Groups (Source Referenced)**
*   **Non-pregnant:** Lindane 10%.
*   **Pregnant & Young Children:** Crotamiton lotion or 5% Permethrin cream.

> **Mnemonic for Treatment: "SPLIT"**
> *   **S**ulfur (for infants)
> *   **P**ermethrin (DOC)
> *   **L**indane (Neurotoxic)
> *   **I**vermectin (Oral)
> *   **T**reat contacts

#### Complications
*   **Secondary Bacterial Infection:** *Staphylococcus aureus* or *Streptococcus pyogenes* infection due to scratching (Impetigo, Cellulitis).
*   **Post-scabetic Pruritus:** Itching may persist for 2–4 weeks after effective treatment due to persistent hypersensitivity to mite antigens. Antihistamines and topical steroids are used.
*   **Crusted (Norwegian) Scabies:** A severe form seen in immunocompromised (e.g., [[HIV  AIDS|HIV]], organ transplant) or elderly patients. Characterized by high mite burden (thousands), thick crusts, and low pruritus. Highly contagious.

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
