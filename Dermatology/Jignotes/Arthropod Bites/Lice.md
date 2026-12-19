---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 102
---

# Lice

### Overview of Lice Infestations (Pediculosis)

[[Pediculosis]] refers to the infestation by lice, which are flattened, wingless, blood-sucking insects belonging to the order Anoplura. They are obligate human parasites. The gravid female louse lays eggs, known as nits, which are firmly glued to the hair shafts or the seams of clothing. The nits moult three times over a period of 2 to 3 weeks to attain maturity, with the entire life cycle lasting approximately one month. 

There are three distinct varieties of lice that infest humans:
1. **Pediculus humanus var. capitis** (Head louse)
2. **Pediculus humanus var. corporis** (Body louse)
3. **Phthirus pubis** (Pubic louse or crab louse)

> [!warning] Diagram Alert
> Life cycle and anatomical comparison of the three human lice species: head louse, body louse, and pubic louse

---

### 1. Pediculosis Capitis (Head Lice)

Infestation of the scalp by the head louse. It is most commonly transmitted through close personal contact and predominantly affects children.

#### Clinical Features
*   **Intense Pruritus:** The most common presenting symptom.
*   **Locations:** Primarily favors the occipital and temporal areas of the scalp.
*   **Excoriations & Secondary Infection:** Scratching leads to oozing, crusting, and secondary bacterial infections (e.g., [[impetigo]], [[furunculosis]]). Severe neglect can lead to matted hair with a foul-smelling purulent discharge.
*   **Lymphadenopathy:** Persistent occipital lymphadenopathy and cervical lymphadenopathy are classic hallmarks of a severe or chronic infestation.

#### Diagnosis
*   Identification of nits (0.5 mm, oval, greyish-white eggs) firmly cemented to the hair shaft close to the scalp surface.
*   *Clinical Pearl:* Unlike epidermal scales (dandruff), which can be easily flicked off, nits are securely glued by a chitinous sheath and can only be slid down the length of the hair shaft with effort.

---

### 2. Pediculosis Corporis (Body Lice)

Infestation by the body louse, which primarily lives and lays eggs in the seams of clothing, only descending to the skin surface to take a blood meal. It is associated with poor hygiene, overcrowding, and homelessness.

#### Clinical Features
*   **Lesions:** Biting releases a mild toxin causing intensely pruritic erythematous macules, wheals, and papules. 
*   **Distribution:** Shoulders, trunk, and buttocks (areas in close contact with clothing seams).
*   **Vagabond's disease:** A result of prolonged, neglected infestation. Characterized by dry, scaly, deeply pigmented skin mixed with extensive excoriations (Morbus erroru), secondary bacterial infections, and thick crusts.

#### Vector for Systemic Diseases
The body louse is a highly significant vector for three major infectious diseases.

> **Mnemonic:** Lice spread **TER**ror!
> *   **T**rench fever (*Bartonella quintana*)
> *   **E**pidemic typhus (*Rickettsia prowazekii*)
> *   **R**elapsing fever (*Borrelia recurrentis*)

---

### 3. Pediculosis Pubis (Pubic Lice / Crabs)

Infestation by *Phthirus pubis*, usually transmitted via sexual contact. The louse clings to the hairs with its mouthparts buried into the skin. Co-screening for other [[sexually transmitted diseases]] (including [[HIV  AIDS|HIV infection]]) is highly recommended.

#### Clinical Features
*   **Intense Pruritus:** Leads to scratching, crusting, and matted hairs.
*   **Distribution:** Primarily affects the pubic region and perianal hairs. The louse may also ascend to involve the thighs, axillae, and eyelashes.
*   **Maculae ceruleae:** Pathognomonic asymptomatic, bluish or slate-colored macules (0.5 cm in diameter) located on the inner thighs and lateral trunk. They represent altered blood pigments deposited in the dermis from the louse bite.
*   **Underwear staining:** Patients frequently notice tiny rust-colored or red blood spots on their underwear.

---

### Summary Comparison Table

| Feature | Pediculosis capitis | Pediculosis corporis | [[Pediculosis pubis]] |
| :--- | :--- | :--- | :--- |
| **Causative Organism** | *Pediculus humanus var. capitis* | *Pediculus humanus var. corporis* | *Phthirus pubis* |
| **Primary Location** | Scalp hair (occipital/temporal) | Seams of clothing | Pubic hair, axillae, eyelashes |
| **Transmission** | Close personal contact, head-to-head | Contaminated clothing/bedding | Sexual contact |
| **Pathognomonic Signs** | Nits cemented to hair shafts | Excoriations on trunk, Vagabond's disease | Maculae ceruleae, tiny blood spots on underwear |
| **Disease Vector?** | No | Yes (Typhus, Trench, Relapsing fever) | No |

---

### Management and Treatment

#### General Measures
*   **Patient Education:** Ensure proper application instructions are thoroughly explained. 
*   **Decontamination:** Clothing, towels, and bedding must be machine-washed in hot water and ironed, especially the seams.
*   **Contact Tracing:** Treat all affected family members and close sexual contacts simultaneously to prevent "ping-pong" re-infestation.

#### Pharmacological Therapy
Because no single treatment is 100% ovicidal (egg-killing), re-treatment after 1 week (7–10 days) is almost always indicated to kill newly hatched nymphs.

1. **Topical Pediculicides (First-Line):**
   *   **[[Permethrin]] 1% cream rinse (Nix):** Applied to completely dry hair (to avoid dilution), left on for at least 10 minutes, and rinsed. Wait 24 hours before shampooing. 
   *   **[[Benzyl benzoate]] 25% emulsion:** Applied overnight and washed off. 
   *   **[[Medical Entomology Insecticides and Control Measures\|Malathion]] 0.5% lotion:** Highly effective with residual action preventing reinfestation. Applied overnight and washed off.
   *   **Dimeticone 4% liquid gel:** A non-neurotoxic, asphyxiating agent that shows superior cure rates in some populations with permethrin resistance.
   *   **Benzyl alcohol 5% (Ulesfia):** Non-neurotoxic, suffocates the lice.

2. **Systemic Therapy:**
   *   **Oral [[Ivermectin]]:** Used for resistant cases. Works by binding to glutamate-gated chloride channels in the parasite, causing paralysis.

3. **Special Scenarios:**
   *   **Eyelash Involvement (Phthiriasis palpebrarum):** Pediculicides are too toxic for the eye. Treatment consists of applying a thick coating of petrolatum twice daily for 8 days to suffocate the lice, followed by mechanical removal of nits. Fluorescein drops or 4% pilocarpine gel are also effective alternatives.
   *   **Pediculosis corporis:** Treatment mostly relies on the disposal, laundering, and ironing of infested clothing rather than applying topical pesticides to the patient.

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
