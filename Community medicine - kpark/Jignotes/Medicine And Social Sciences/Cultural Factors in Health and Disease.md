---
status: pending
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 138
---

# Cultural Factors in Health and Disease

Culture is defined as "learned behavior which has been socially acquired". It is the product of human societies and includes customs, beliefs, laws, religion, and moral precepts. These factors deeply influence health behaviors, perception of illness, and utilization of health services.

#### **1. Concept of Aetiology and Cure**
In many rural and traditional societies, the causes of disease are broadly classified into two groups:

*   **Supernatural Causes:**
    *   **Wrath of Gods/Goddesses:** Diseases like [[Chickenpox]] and [[Smallpox]] were often attributed to the anger of deities (e.g., *Sitala Mata*). Treatment often involves *pujas* rather than drugs.
    *   **Breach of Taboo:** Violation of social prohibitions (e.g., sexual intercourse with a menstruating woman) is believed to cause venereal diseases.
    *   **Past Sins:** Diseases like [[Leprosy]] and [[Tuberculosis]] are often viewed as punishment for sins committed in past lives.
    *   **Evil Eye:** Common belief that children are susceptible to the "evil eye," leading to the use of charms and amulets.
    *   **Spirit Intrusion:** Hysteria and epilepsy are sometimes attributed to possession by evil spirits or ghosts.

*   **Physical Causes:**
    *   **Weather:** Exposure to heat is blamed for *loo* (heat stroke).
    *   **Impure Water:** Recognized as a cause of disease.
    *   **Impure Blood:** Skin conditions like boils and scabies are often attributed to "impure blood".

---

#### **2. Environmental Sanitation**
Cultural habits significantly impact environmental hygiene and disease transmission:

*   **Disposal of Human Excreta:** Open defecation is a time-honored practice in many rural areas, often preferred over latrines due to the belief that latrines are dirty or meant for city dwellers. This promotes Soil Pollution and hookworm infestation.
*   **Disposal of Wastes:** Refuse is often thrown in front of houses or allowed to accumulate. Cow dung is stored for fuel (cakes), creating breeding grounds for flies.
*   **Water Supply:**
    *   Village wells and ponds serve as social gathering spots but are often polluted by bathing, washing clothes, and washing animals.
    *   Rivers are considered "holy," leading to the practice of drinking raw river water during pilgrimages, which spreads [[Cholera]] and gastroenteritis.
    *   Step-wells were historically linked to Guineaworm disease.
*   **Housing:** Often ill-ventilated and dark due to fear of thieves or ghosts, leading to respiratory diseases like Tuberculosis. Animals (cattle) are often kept within the dwelling.

---

#### **3. Food Habits**
Food habits are deeply rooted in religion, custom, and beliefs:

*   **Vegetarianism:** High social value in Hindu society. Muslims generally avoid pork, and Hindus avoid beef.
*   **Hot and Cold Foods:** Foods are classified based on their perceived effect on the body rather than nutritional value.
    *   *Hot Foods:* Meat, fish, eggs, jaggery (often avoided in pregnancy).
    *   *Cold Foods:* Curd, milk, vegetables.
*   **Eating Order:** In many traditional homes, men eat first, and women eat last (often leftovers), leading to higher rates of [[Integrated Child Development Services\|Malnutrition]] and [[Definition and Classification of Anemia|Anemia]] in women.
*   **Adulteration:** Milk is often watered down due to the belief that boiling pure milk will dry up the donor animal's secretion.
*   **Addictions:** Social sanction for alcohol or cannabis in certain groups affects health.

---

#### **4. Maternal and Child Health (MCH)**
Customs regarding pregnancy and child-rearing vary widely:

| Category | Practices | Clinical Relevance |
| :--- | :--- | :--- |
| **Good Customs** | Prolonged Breastfeeding, oil massage, sun exposure. | Promotes nutrition, Vitamin D, and bonding. |
| **Bad Customs** | Dietary restrictions (avoiding nutritious foods like eggs/milk during pregnancy), delivery by untrained dais, cutting umbilical cord with unsterile instruments, branding the skin. | Causes Malnutrition, [[Neonatal Tetanus]], and sepsis. |
| **Unimportant** | Piercing of ears and nose. | Generally harmless if hygienic. |
| **Uncertain** | Application of *Kajal* (black soot) to eyes to ward off evil eye. | Risk of [[Trachoma]] and eye infections. |

*   **Son Preference:** Strong desire for a male child contributes to large family size and neglect of the female child.

---

#### **5. Personal Hygiene**
*   **Oral Hygiene:** Use of neem twigs, ash, or charcoal is common. While neem has medicinal properties, rough use can damage gums.
*   **Bathing:** Religious rituals often mandate bathing (e.g., after menstruation or childbirth), which promotes hygiene. However, use of common village ponds can spread infection.
*   **Smoking:**
    *   *Hookah:* Shared smoking can spread TB.
    *   *Reverse Smoking:* Burning end inside the mouth (Andhra Pradesh) is linked to Oral Cancer.
*   **Purdah System:** Observance of purdah (seclusion) deprives women of sunlight, leading to [[Osteomalacia]] and Vitamin D deficiency, and increases TB risk due to confinement.
*   **Wearing Shoes:** Walking barefoot is common in rural areas, facilitating [[Hookworm Infection|Hookworm]] transmission.
*   **Circumcision:** A religious practice among Muslims/Jews; associated with lower rates of penile and cervical cancer.

---

#### **6. Sex and Marriage**
*   **Marriage:** Universality of marriage in India. Early marriage is common, leading to teenage pregnancies, low birth weight babies, and high maternal mortality.
*   **Sexual Taboos:** Menstruation is often considered a time of "uncleanness," with restrictions on worship and intercourse.

---

#### **7. Acculturation**
*   **Definition:** Acculturation is the process of culture contact where there is an exchange of cultural traits between groups.
*   **Impact on Health:** Can be beneficial (adoption of modern medicine, hygiene) or harmful (adoption of tobacco, alcohol, fast food, sedentary lifestyle).
*   **Methods:** Occurs through trade, industrialization, education, and conquest.

---

### **Summary Mnemonic: "C-H-E-F M-A-P-S"**
*   **C**oncept of Etiology (Supernatural vs Physical)
*   **H**ygiene (Personal - Bathing, Oral)
*   **E**nvironmental Sanitation (Water, Excreta)
*   **F**ood Habits (Veg, Hot/Cold)
*   **M**aternal & Child Health (Good/Bad customs)
*   **A**cculturation
*   **P**urdah & Practices (Shoes, Smoking)
*   **S**ex & Marriage (Early marriage)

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
