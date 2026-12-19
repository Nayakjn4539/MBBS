---
status: pending
tags: []
subject: Gynaecology
topic: Sexually Transmitted Diseases
up: 227
---

# Pediculosis Pubis

### Introduction
Pediculosis pubis, commonly known as **crabs**, is an infestation by the crab louse *Phthirus pubis*. It is a common parasitic infection that primarily affects the pubic hair but can spread to other hairy areas of the body. It is classified as a sexually transmitted disease (STD), though non-sexual transmission is possible through fomites.

---

### Etiology and Organism Characteristics
*   **Causative Agent:** *Phthirus pubis* (the crab louse).
*   **Morphology:**
    *   The adult louse is short and broad, measuring **0.8–1.2 mm** in length.
    *   It is visible to the naked eye.
    *   It has large claws on its second and third pairs of legs, adapted for grasping coarse hair (like pubic, axillary, or chest hair).
*   **Life Cycle:**
    *   **Adult Life Span:** Approximately **2 weeks**.
    *   **Reproduction:** Females produce about 25 ova (eggs) during their lifespan.
    *   **Incubation:** Nits (eggs) incubate for roughly **1 week**.
    *   **Maturation:** Nymphs hatch and mature into adults over the subsequent **2 weeks**.

---

### Transmission and Pathogenesis
*   **Mode of Transmission:**
    *   **Sexual Contact:** This is the primary route. It is highly contagious during intimate contact.
    *   **Fomites:** Transmission can occur through contaminated bedding, towels, or clothing, though the louse dies within 24–48 hours away from the host.
*   **Site of Infestation:**
    *   Primary: Pubic hair.
    *   Secondary spread: Adjacent hair of the **chest**, **abdomen**, **legs**, and **buttocks**.
    *   Rarely: **Eyelashes** (Phthiriasis palpebrarum), eyebrows, and axilla.
    *   *Note:* It typically spares the scalp.
*   **Pathogenesis of Symptoms:** The intense **pruritus** (itching) is caused by hypersensitivity to louse saliva and excreta injected during feeding.

---

### Clinical Features
**Symptoms**
*   **Pruritus:** The hallmark symptom is intense itching in the pubic area, often worse at night.
*   **Visual sighting:** Patients may report seeing "crawling" specks or eggs attached to hairs.

**Signs**
*   **Lice and Nits:** Adult lice or nits (eggs) attached firmly to the base of hair shafts.
*   **Maculae Caeruleae:** Characteristic bluish-gray macules (0.5–1 cm) may appear on the lower abdomen or thighs. These are caused by the breakdown of blood pigments by louse saliva.
*   **Excoriations:** Scratch marks, crusting, and secondary bacterial infection (e.g., *[[Staphylococcus aureus]]*) due to intense scratching.
*   **Inguinal Lymphadenopathy:** May be present due to secondary infection or inflammation.
*   **Eyelash Involvement:** Presence of nits or crusts on the eyelids (often seen in children; suspect sexual abuse if found in children, though close parental contact is also a cause).

---

### Diagnosis
The diagnosis is primarily clinical.
1.  **Direct Visualization:** Identification of live lice or nits on hair shafts. A magnifying glass or dermatoscope is helpful.
2.  **Microscopy:** If in doubt, a hair shaft with a nit or a louse can be examined under a microscope to confirm the species.

---

### Treatment
Treatment involves eradication of the parasite and nits.

#### 1. Topical Pediculicides (First-Line)
| Agent | Formulation | Instructions | Notes |
| :--- | :--- | :--- | :--- |
| **[[Permethrin]]** | 1% Cream/Lotion | Apply to affected areas; wash off after **10 minutes**. | Drug of choice. Safe for pregnancy and lactation. |
| **Pyrethrins with piperonyl butoxide** | Shampoo/Mousse | Apply to dry hair; wash off after **10 minutes**. | Safe for pregnancy and lactation. |

#### 2. Alternative Regimens (Resistance or Failure)
*   **[[Medical Entomology Insecticides and Control Measures\|Malathion]] 0.5% Lotion:** Applied for **8–12 hours** and then rinsed off. Used when resistance to pyrethroids is suspected.
*   **[[Ivermectin]] (Oral):**
    *   **Dose:** 200 mcg/kg as a single dose.
    *   **Repeat:** A second dose may be required in **2 weeks** to kill nymphs hatched from surviving eggs.
*   **Lindane 1% Shampoo:** (Second-line due to neurotoxicity). Apply for 4 minutes and wash off. *Contraindicated* in pregnancy, lactation, children <2 years, or those with seizure disorders.

#### 3. Specific Management for Eyelashes
*   Do **not** use standard pediculicides near the eyes due to irritation.
*   Apply occlusive ophthalmic ointment (e.g., petrolatum) to eyelid margins twice daily for 10 days to smother lice.
*   Manual removal of nits.

---

### Patient Counseling and Follow-Up
*   **Partner Notification:** Sexual partners within the last **30 days** should be evaluated and treated.
*   **Abstinence:** Avoid sexual contact until both the patient and partners are cured.
*   **Decontamination:**
    *   Machine wash bedding, clothing, and towels used within the 2–3 days prior to treatment in hot water (at least 50°C) and dry on a hot cycle.
    *   Items that cannot be washed can be sealed in a plastic bag for **2 weeks** (adults die within 48 hours, but eggs hatch in ~1 week, so 2 weeks ensures nymph death).
*   **Re-evaluation:** Patients should be re-evaluated after 1 week if symptoms persist. Retreatment may be necessary.
*   **Screening:** Screen for other STDs (HIV, Syphilis, Gonorrhea, Chlamydia) as coinfection is common.

> [!warning] Diagram Alert
> Illustration of Phthirus pubis clinging to a hair shaft with large claws, comparing it to the longer, thinner body of Pediculus humanus (head/body louse)

---

**Mnemonic for Treatment:** **P.P.** for **P**ubic **P**ediculosis
*   **P**ermethrin (1%)
*   **P**yrethrins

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
