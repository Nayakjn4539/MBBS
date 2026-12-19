---
status: pending
tags: []
subject: Community medicine
topic: Mental Health
up: 555
---

# What are the substances used in drug abuse

### Classification of Substances Used in Drug Abuse

According to the **ICD-10 classification**, psychoactive drugs (dependence-producing substances) that can lead to mental and behavioral disorders are classified into several distinct categories. 

> [!warning] Diagram Alert
> Flowchart depicting the broad classification of psychoactive substances into Depressants, Stimulants, Hallucinogens, and Miscellaneous groups with their respective sub-types

### 1. The 10 Major ICD-10 Categories of Psychoactive Substances

1.  **Alcohol:** The only drug whose self-induced intoxication is socially acceptable in many cultures. It is a primary and continuous _central nervous system depressant_ (not a stimulant).
2.  **Opioids:** Includes heroin, morphine, codeine, methadone, and pethidine. They produce a rapid tolerance and strong psychic dependence.
3.  **Cannabinoids:** Derived from the hemp plant (_Cannabis sativa, C. indica_). Includes marijuana, hashish, charas, bhang, and ganja. 
4.  **Sedatives or Hypnotics:** Includes barbiturates (e.g., pentobarbital, secobarbital) and benzodiazepines. These act as central nervous system depressants and are often used as sleeping pills.
5.  **Cocaine:** Derived from coca leaves, acting as a potent central nervous stimulant producing excitement and heightened awareness, but notably produces _no physical dependence or withdrawal symptoms per se_.
6.  **Other Stimulants (including Caffeine):** Includes synthetic drugs like amphetamines (Benzedrine, Dexedrine, Methedrine). Often called "superman" drugs because they boost energy, self-confidence, and mood.
7.  **Hallucinogens:** Includes LSD (Lysergic acid diethylamide). These are potent psychotogenic agents that alter the normal structuring of perception (e.g., colors are heard, music becomes palpable) without producing physical dependence.
8.  **Tobacco:** Contains nicotine. It is the most widely used psychoactive substance globally and causes more premature deaths than all other psychoactive substances combined.
9.  **Volatile Solvents:** Includes glue, petrol, diethyl ether, chloroform, nitrous oxide, paint thinner, and correction fluid. Sniffing these acts as a CNS depressant and can result in sudden death, brain damage, or lead encephalopathy.
10. **Other Psychoactive Substances:** Includes anabolic steroids (used for muscle mass, causing mood swings and aggression) and drugs from different classes used in combination.

---

### 🧠 Fun Mnemonic to Remember the Categories!

To remember the main categories of abused substances easily, use this funny mnemonic:
👉 **"<u>A</u>ll <u>O</u>ld <u>C</u>ats <u>S</u>ecretly <u>C</u>hew <u>S</u>ticky <u>H</u>allucinogenic <u>T</u>obacco <u>V</u>ines"**

*   **<u>A</u>**ll = **A**lcohol
*   **<u>O</u>**ld = **O**pioids
*   **<u>C</u>**ats = **C**annabinoids
*   **<u>S</u>**ecretly = **S**edatives/Hypnotics
*   **<u>C</u>**hew = **C**ocaine
*   **<u>S</u>**ticky = **S**timulants (Other)
*   **<u>H</u>**allucinogenic = **H**allucinogens
*   **<u>T</u>**obacco = **T**obacco
*   **<u>V</u>**ines = **V**olatile solvents

---

### Common Substances of Abuse: A Quick Reference Table

| **Category** | **Examples / Common Names** | **Primary Effects on the Body** |
| :--- | :--- | :--- |
| **Opioids** | Heroin (smack/brown sugar), Morphine, Pethidine | Strong psychic dependence, extreme craving, pain relief, severe withdrawal. |
| **Cannabinoids** | Marijuana, Hashish, Charas, Ganja, Bhang | Dreamy state, relaxation, euphoria, altered time/space perception. |
| **Stimulants** | Amphetamines, Caffeine, Cocaine | Mood elevation, elation, increased alertness, heightened awareness. |
| **Sedatives** | Barbiturates, Benzodiazepines | Sedation, physical and psychic dependence. |
| **Hallucinogens**| LSD | Distorted visual and auditory perception, depersonalization, pseudohallucinations. |
| **Solvents** | Glue, Petrol, Paint thinner | Confusion, disorientation, ataxia, delusions, grandiosity. |

---

### 🩺 Clinical Relevance & Presentation

When examining a patient suspected of substance abuse, look for the following classical signs of drug addiction:
*   **Physical Signs:** Unsteady gait, clumsy movements, tremors, slurring of speech, reddening and puffiness of eyes, or unclear vision.
*   **Inspection Findings:** Fresh or multiple injection marks on the body, blood stains on clothes, weight loss, and loss of appetite.
*   **Behavioral Changes:** Loss of interest in sports or daily routine, changing moods, temper tantrums, acute anxiety, depression, passivity, or profound emotional detachment. 
*   **Dependence & Withdrawal:** Identify if the patient requires increasing doses to achieve the same effect (*Tolerance*), or if abrupt cessation causes physiological discomfort, irrational behavior, nausea, or watering of eyes/nose (*Physical Dependence / Withdrawal Syndrome*)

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
