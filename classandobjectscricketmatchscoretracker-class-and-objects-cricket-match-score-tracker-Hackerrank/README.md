# [Class and Objects - Cricket Match Score Tracker](https://www.hackerrank.com/contests/pua4th-sem-b-tech/challenges/class-and-objects-cricket-match-score-tracker/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Imagine you are developing a Cricket Match Score Tracker application for a cricket organization. The application is designed to help scorekeepers input and track innings details for various matches. The goal is to easily record the batting team's name, the runs scored in an innings, and the inning number, which helps coaches, players, and fans keep track of the match's progress.</p>

<p>In this application, each inning is represented as an object that holds essential details, making it easier to manage and display information about the ongoing cricket match.</p>

<p>**Program Specification**s</p>

<p>Class Name: Innings</p>

<ul>
<li>Member Variables:</li>
<li>String number (to store the innings number).</li>
<li>String battingTeam (to store the name of the batting team).</li>
<li>Long runs (to store the runs scored by the batting team).</li>
<li>Method:</li>
<li>void displayInningsDetails() (to display the details of the innings).</li>
</ul>

<p>Class Name: Main</p>

<ul>
<li>This class contains the main method to interact with the user and test the Innings class.</li>
</ul></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ol>
<li>The user is prompted to enter the innings number (String).</li>
<li>The user is then asked to input the batting team name (String).</li>
<li>Finally, the user is prompted to enter the runs scored (Long).</li>
</ol></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>NA</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ol>
<li>The output displays the details of the innings in a structured format, with each piece of information labeled (Innings number, Batting Team, Runs scored).</li>
<li>Each label and its corresponding value should be separated by a colon (:) and a space.</li>
<li>The output should be printed on separate lines.</li>
</ol></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Firstinnings</span>
<span class="err">CSK</span>
<span class="err">200</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter the innings number</span>
<span class="err">Enter the BattingTeam</span>
<span class="err">Enter the runs scored</span>
<span class="err">Innings Details :</span>
<span class="err">Innings number : Firstinnings</span>
<span class="err">BattingTeam :CSK</span>
<span class="err">Runs scored :200</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Secondinnings</span>
<span class="err">MI</span>
<span class="err">150</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter the innings number</span>
<span class="err">Enter the BattingTeam</span>
<span class="err">Enter the runs scored</span>
<span class="err">Innings Details :</span>
<span class="err">Innings number : Secondinnings</span>
<span class="err">BattingTeam :MI</span>
<span class="err">Runs scored :150</span>
</pre></div>
</div></div></div></div>