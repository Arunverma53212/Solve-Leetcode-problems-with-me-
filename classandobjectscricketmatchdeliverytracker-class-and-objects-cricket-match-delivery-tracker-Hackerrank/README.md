# [Class and Objects - Cricket Match Delivery Tracker](https://www.hackerrank.com/contests/pua4th-sem-b-tech/challenges/class-and-objects-cricket-match-delivery-tracker/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Imagine you're developing a Cricket Match Delivery Tracker system for a sports analytics company. This system helps track and display key details of each delivery (ball) bowled in a cricket match. For each delivery, the system records details like the over number, ball number, the number of runs scored, and the players involved (batsman, bowler, and non-striker).</p>

<p>This tool is useful for match commentators, statisticians, and coaches who want to log every ball and analyze the match in real-time. Your task is to develop an object-oriented program to input delivery details and display them in a user-friendly format.</p>

<p><strong>Program Specifications</strong> </p>

<p>Class Name: Delivery</p>

<ul>
<li>Member Variables:</li>
<li>Long Over (to store the over number).</li>
<li>Long Ball (to store the ball number).</li>
<li>Long Runs (to store the runs scored on that delivery).</li>
<li>String Batsman (to store the name of the batsman).</li>
<li>String Bowler (to store the name of the bowler).</li>
<li>String NonStriker (to store the name of the non-striker).</li>
<li>Method:</li>
<li>void displayDeliveryDetails() (to display the details of the delivery).</li>
</ul>

<p>Class Name: Main</p>

<ul>
<li>This class contains the main method to interact with the user and test the Delivery class.</li>
</ul></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ol>
<li>The user is prompted to enter the over number (Long).</li>
<li>Next, the user is asked to input the ball number (Long).</li>
<li>The user is then prompted to enter the runs scored (Long).</li>
<li>The user is asked to input the batsman’s name (String).</li>
<li>The user is prompted to enter the bowler’s name (String).</li>
<li>Finally, the user is asked to input the non-striker’s name (String).</li>
</ol></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>NA      </p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ol>
<li>The output should display the details of the delivery in a structured format, with each piece of information labeled (Over, Ball, Runs, Batsman, Bowler, NonStriker).</li>
<li>Each label and its corresponding value should be separated by a colon (:) and a space.</li>
<li>The output should be printed on separate lines.</li>
</ol></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">1</span>
<span class="err">1</span>
<span class="err">0</span>
<span class="err">Virat Kohli</span>
<span class="err">Jasprit Bumrah</span>
<span class="err">Rohit Sharma</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter the over</span>
<span class="err">Enter the ball</span>
<span class="err">Enter the runs</span>
<span class="err">Enter the batsman name</span>
<span class="err">Enter the bowler name</span>
<span class="err">Enter the nonStriker name</span>
<span class="err">Delivery Details :</span>
<span class="err">Over : 1</span>
<span class="err">Ball : 1</span>
<span class="err">Runs : 0</span>
<span class="err">Batsman : Virat Kohli</span>
<span class="err">Bowler : Jasprit Bumrah</span>
<span class="err">NonStriker : Rohit Sharma</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">5</span>
<span class="err">3</span>
<span class="err">6</span>
<span class="err">AB de Villiers</span>
<span class="err">Pat Cummins</span>
<span class="err">David Warner</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter the over</span>
<span class="err">Enter the ball</span>
<span class="err">Enter the runs</span>
<span class="err">Enter the batsman name</span>
<span class="err">Enter the bowler name</span>
<span class="err">Enter the nonStriker name</span>
<span class="err">Delivery Details :</span>
<span class="err">Over : 5</span>
<span class="err">Ball : 3</span>
<span class="err">Runs : 6</span>
<span class="err">Batsman : AB de Villiers</span>
<span class="err">Bowler : Pat Cummins</span>
<span class="err">NonStriker : David Warner</span>
</pre></div>
</div></div></div></div>