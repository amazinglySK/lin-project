from manim import *
import numpy as np

# Scene 0: What is Learning?
class Scene0_WhatIsLearning(Scene):
    def construct(self):
        # Main question
        question = Text("What is Learning?", font_size=72, color=BLUE)
        question.center()
        
        self.play(Write(question), run_time=3)
        
        # Fade out
        self.wait(5)
        self.play(FadeOut(question), run_time=2)


# Scene 0.1: Frank Rosenblatt Introduction
class Scene01_FrankRosenblatt(Scene):
    def construct(self):
        # Title
        title = Text("Frank Rosenblatt (1928-1971)", font_size=48, color=BLUE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Try to load Rosenblatt's image (you'll need to add this to images folder)
        try:
            img = ImageMobject("images/rosenblatt.jpg").scale_to_fit_height(4).to_edge(LEFT, buff=1.5)
        except:
            # Fallback if image not found
            img_rect = Rectangle(height=4, width=3, color=GRAY, fill_opacity=0.3)
            img_rect.shift(LEFT * 3)
            img_label = Text("Frank Rosenblatt\n(Image)", font_size=24, color=GRAY)
            img_label.move_to(img_rect)
        
        # Paper title and details
        paper_title = VGroup(
            Text("\"The Perceptron: A Probabilistic Model", font_size=28, color=YELLOW),
            Text("for Information Storage and", font_size=28, color=YELLOW), 
            Text("Organization in the Brain\" (1958)", font_size=28, color=YELLOW),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(RIGHT * 2)
        
        # Animations
        self.play(FadeIn(img), run_time=2)
        self.wait(1)
        self.play(Write(paper_title), run_time=3)
        self.wait(5)
        
        # Fade out all elements
        all_elements = Group(title, img, paper_title)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 0.2: Transition to Neural Networks
class Scene02_TransitionToNN(Scene):
    def construct(self):
        # Title
        title = Text("Limitations & Evolution", font_size=48, color=BLUE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Main content as bulleted list
        bullet_points = VGroup(
            Text("• Rosenblatt's Perceptron is revolutionary", font_size=32, color=GREEN),
            Text("• It captures the general idea of how something should be learned", font_size=32, color=WHITE),
            Text("• But, such a single-layer system with limited weights and biases\n  cannot capture the complexity of real-world systems", font_size=28, color=ORANGE),
            Text("• To address this, we introduce Neural Networks", font_size=32, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullet_points.center()
        
        # Animate each bullet point with 1-second wait
        for point in bullet_points:
            self.play(Write(point), run_time=2)
            self.wait(3)
        
        # Fade out all elements
        all_elements = VGroup(title, bullet_points)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)

class GradientDescentVisualization(Scene):
    def construct(self):
        # Title
        title = Text("Gradient Descent", font_size=48, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait()
        
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 5, 1],
            x_length=10,
            y_length=5,
            axis_config={"color": WHITE, "include_tip": True, "tip_shape": StealthTip},
            tips=True
        ).shift(DOWN * 0.5)
        
        # Labels
        x_label = MathTex("w", font_size=36).next_to(axes.x_axis.get_end(), RIGHT)
        y_label = MathTex("C(w)", font_size=36).next_to(axes.y_axis.get_end(), UP)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait()
        
        # Quadratic cost function
        def cost_function(x):
            return 0.3 * (x - 0.5) ** 2 + 1
        
        curve = axes.plot(
            cost_function,
            x_range=[-3, 4],
            color=BLUE,
            stroke_width=6
        )
        
        self.play(Create(curve), run_time=2)
        self.wait()
        
        # Mark the global minimum
        min_x = 0.5
        min_y = cost_function(min_x)
        min_point = Dot(axes.c2p(min_x, min_y), color=RED, radius=0.08)
        min_label = MathTex("C_{\\text{min}}(w)", font_size=28, color=RED)
        min_label.next_to(axes.c2p(min_x, min_y), DOWN*1.2, buff=0.1)
        min_arrow = Arrow(
            min_label.get_top(),
            axes.c2p(min_x, min_y),
            color=RED,
            buff=0.1,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.2
        )
        
        self.play(
            Create(min_point),
            Write(min_label),
        )
        self.wait()
        
        # Initial weight position
        initial_x = 2.5
        initial_y = cost_function(initial_x)
        
        # Create the moving dot
        current_dot = Dot(axes.c2p(initial_x, initial_y), color=PURPLE, radius=0.12)
        current_dot.set_z_index(10)
        
        initial_label = Text("Initial\nweight", font_size=24, color=PURPLE)
        initial_label.next_to(axes.c2p(initial_x, initial_y), UP + RIGHT, buff=0.2)
        initial_arrow = Arrow(
            initial_label.get_bottom(),
            axes.c2p(initial_x, initial_y),
            color=PURPLE,
            buff=0.1,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        self.play(
            Create(current_dot),
            Write(initial_label),
            Create(initial_arrow)
        )
        self.wait()
        
        # Remove initial labels
        self.play(
            FadeOut(initial_label),
            FadeOut(initial_arrow)
        )
        
        # Gradient descent parameters
        learning_rate = 0.3
        num_steps = 12
        
        # Perform gradient descent
        x_current = initial_x
        path_points = [axes.c2p(x_current, cost_function(x_current))]
        
        for step in range(num_steps):
            # Calculate gradient (derivative of cost function)
            gradient = 0.6 * (x_current - 0.5)
            
            # Show gradient vector at current position
            y_current = cost_function(x_current)
            current_pos = axes.c2p(x_current, y_current)
            
            # Create tangent line to show gradient
            tangent_length = 1.2
            tangent_start = axes.c2p(x_current - tangent_length/2, 
                                    y_current - gradient * tangent_length/2)
            tangent_end = axes.c2p(x_current + tangent_length/2, 
                                  y_current + gradient * tangent_length/2)
            tangent_line = Line(tangent_start, tangent_end, color=YELLOW, stroke_width=3)
            tangent_line.set_z_index(5)
            
            # Gradient arrow
            gradient_arrow = Arrow(
                current_pos,
                axes.c2p(x_current + 0.5, y_current + gradient * 0.5),
                color=ORANGE,
                buff=0,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.2
            )
            gradient_arrow.set_z_index(5)
            
            # Gradient label (only show on first step)
            if step == 0:
                gradient_label = MathTex("\\nabla C(w)", font_size=28, color=ORANGE)
                gradient_label.next_to(gradient_arrow, RIGHT, buff=0.1)
                self.play(
                    Create(tangent_line),
                    Create(gradient_arrow),
                    Write(gradient_label),
                    run_time=0.8
                )
                self.wait(0.5)
                self.play(FadeOut(gradient_label), run_time=0.3)
            else:
                self.play(
                    Create(tangent_line),
                    Create(gradient_arrow),
                    run_time=0.4
                )
            
            # Update weight
            x_new = x_current - learning_rate * gradient
            y_new = cost_function(x_new)
            new_pos = axes.c2p(x_new, y_new)
            
            # Draw arrow showing the step
            step_arrow = Arrow(
                current_pos,
                new_pos,
                color=GREEN,
                buff=0.12,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.15
            )
            step_arrow.set_z_index(8)
            
            path_points.append(new_pos)
            
            # Animate the movement
            self.play(
                Create(step_arrow),
                current_dot.animate.move_to(new_pos),
                run_time=0.5
            )
            
            # Fade out the visual aids after showing
            self.play(
                FadeOut(tangent_line),
                FadeOut(gradient_arrow),
                FadeOut(step_arrow),
                run_time=0.3
            )
            
            x_current = x_new
            
            # Stop if we're very close to minimum
            if abs(x_current - min_x) < 0.01:
                break
        
        # Draw the path taken
        path = VMobject(color=GREEN, stroke_width=3)
        path.set_points_as_corners(path_points)
        
        self.play(Create(path), run_time=1.5)
        self.wait()
        
        # Final annotation
        convergence_text = Text("Converged to minimum!", font_size=32, color=GREEN)
        convergence_text.to_edge(DOWN, buff=0.25)
        
        self.play(Write(convergence_text))
        self.wait(2)
        
        # Show the update formula
        formula = MathTex(
            "w' = w - \\alpha \\nabla C(w)",
            font_size=40,
            color=YELLOW
        )
        formula_box = SurroundingRectangle(formula, color=YELLOW, buff=0.2)
        formula_group = VGroup(formula, formula_box).to_corner(UR, buff=0.5)
        
        self.play(
            FadeOut(convergence_text),
            Write(formula),
            Create(formula_box)
        )
        
        # Fade out all elements
        all_elements = VGroup(
            title, axes, x_label, y_label, curve, min_point, min_label,
            current_dot, path, formula, formula_box
        )
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 1: Perceptron Structure
class Scene1_PerceptronStructure(Scene):
    def construct(self):
        # Title
        title = Text("The Perceptron", font_size=48, color=BLUE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=2)
        self.wait(2)
        
        # Create input nodes with labels
        x1_circle = Circle(radius=0.3, color=GREEN, fill_opacity=0.5)
        x1_label = MathTex("x_1", font_size=28).move_to(x1_circle)
        x1_node = VGroup(x1_circle, x1_label)
        
        x2_circle = Circle(radius=0.3, color=GREEN, fill_opacity=0.5)
        x2_label = MathTex("x_2", font_size=28).move_to(x2_circle)
        x2_node = VGroup(x2_circle, x2_label)
        
        bias_circle = Circle(radius=0.3, color=GREEN, fill_opacity=0.5)
        bias_label = MathTex("1", font_size=28).move_to(bias_circle)
        bias_node = VGroup(bias_circle, bias_label)
        
        # Group input nodes vertically
        input_nodes = VGroup(x1_node, x2_node, bias_node)
        input_nodes.arrange(DOWN, buff=0.8)
        
        # Create output node with label
        output_circle = Circle(radius=0.4, color=BLUE, fill_opacity=0.5)
        output_label = MathTex("z", font_size=32).move_to(output_circle)
        output_node = VGroup(output_circle, output_label)
        
        # Create activation function box
        activation_box = Rectangle(height=1.2, width=1.8, color=RED)
        activation_label = MathTex("f(z)", color=RED, font_size=28).move_to(activation_box)
        activation_group = VGroup(activation_box, activation_label)
        
        # Create final output node
        final_circle = Circle(radius=0.5, color=ORANGE, fill_opacity=0.5)
        final_label = MathTex("\\text{output}", font_size=24).move_to(final_circle)
        final_output = VGroup(final_circle, final_label)
        
        # Arrange main components horizontally
        main_flow = VGroup(input_nodes, output_node, activation_group, final_output)
        main_flow.arrange(RIGHT, buff=1.5)
        main_flow.center()
        
        # Create connection lines after positioning
        w1_line = Line(x1_circle.get_right(), output_circle.get_left(), color=YELLOW)
        w2_line = Line(x2_circle.get_right(), output_circle.get_left(), color=YELLOW)
        b_line = Line(bias_circle.get_right(), output_circle.get_left(), color=YELLOW)
        
        activation_line = Line(output_circle.get_right(), activation_box.get_left(), color=WHITE)
        final_line = Line(activation_box.get_right(), final_circle.get_left(), color=WHITE)
        
        # Create weight labels positioned relative to lines
        w1_label = MathTex("w_1", color=YELLOW, font_size=24)
        w1_label.next_to(w1_line.get_center(), UP, buff=0.15)
        
        w2_label = MathTex("w_2", color=YELLOW, font_size=24)
        w2_label.next_to(w2_line.get_center(), DOWN, buff=0.15)
        
        b_label = MathTex("b", color=YELLOW, font_size=24)
        b_label.next_to(b_line.get_center(), DOWN, buff=0.15)
        
        # Group all weight elements
        weight_elements = VGroup(w1_line, w2_line, b_line, w1_label, w2_label, b_label)
        connection_lines = VGroup(activation_line, final_line)
        
        # Formula at bottom
        formula = MathTex(
            "z = \\sum_{i=1}^{n} w_i x_i + b",
            color=WHITE,
            font_size=36
        )
        formula_box = SurroundingRectangle(formula, color=BLUE, buff=0.3)
        formula_group = VGroup(formula, formula_box)
        formula_group.to_edge(DOWN, buff=0.8)
        
        # Animations
        self.play(Create(input_nodes), run_time=2)
        self.wait(1.5)
        
        self.play(Create(weight_elements), run_time=2)
        self.wait(1.5)
        
        self.play(Create(output_node), run_time=1.5)
        self.wait(1.5)
        
        self.play(Write(formula_group), run_time=2)
        self.wait(2)
        
        self.play(
            Create(connection_lines),
            Create(activation_group),
            run_time=2
        )
        self.wait(1.5)
        
        self.play(Create(final_output), run_time=1.5)
        
        # Fade out all elements
        all_elements = VGroup(
            title, input_nodes, weight_elements, output_node, 
            formula_group, connection_lines, activation_group, final_output
        )
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 2: Step Function
class Scene2_StepFunction(Scene):
    def construct(self):
        title = Text("Step Function", font_size=48, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Create axes
        axes = Axes(
            x_range=[-3, 5, 1],
            y_range=[-0.5, 3, 0.5],
            x_length=8,
            y_length=4,
            axis_config={"color": WHITE, "tip_shape": StealthTip},
            tips=True
        ).shift(DOWN * 0.5)
        
        x_label = axes.get_x_axis_label("z", edge=RIGHT, direction=DOWN)
        y_label = axes.get_y_axis_label("f(z)", edge=UP, direction=LEFT)
        
        # Threshold value
        phi = 2
        
        # Step function (using discontinuous pieces)
        step_left = axes.plot(
            lambda x: 0.05,
            x_range=[-3, phi],
            color=ORANGE,
            stroke_width=6
        )
        
        step_right = axes.plot(
            lambda x: 1.5,
            x_range=[phi, 5],
            color=ORANGE,
            stroke_width=6
        )
        
        # Vertical dotted line at threshold
        threshold_line = DashedLine(
            axes.c2p(phi, 0),
            axes.c2p(phi, 1.5),
            color=ORANGE
        )
        
        # Points at discontinuity
        open_circle = Circle(radius=0.08, color=ORANGE).move_to(axes.c2p(phi, 0.05))
        filled_dot = Dot(axes.c2p(phi, 1.5), color=ORANGE, radius=0.08)
        
        # Labels
        phi_label = MathTex("\\varphi", color=ORANGE).next_to(axes.c2p(phi, 0), DOWN)
        zero_label = MathTex("0").next_to(axes.c2p(0, 0), DOWN + LEFT, buff=0.15)
        one_label = MathTex("1").next_to(axes.c2p(0, 1.5), LEFT, buff=0.15)
        
        # Function definition
        func_def = MathTex(
            "f(z) = \\begin{cases} 0, & \\text{if } z < \\varphi \\\\ 1, & \\text{if } z \\geq \\varphi \\end{cases}",
            font_size=36
        ).to_edge(UR, buff=1.5)

        self.play(Write(func_def), run_time=2)
        self.wait(1.5)
        
        # Animations
        self.play(Create(axes), Write(x_label), Write(y_label), run_time=2)
        self.wait(1)
        self.play(
            Create(step_left),
            Create(step_right),
            Create(threshold_line),
            run_time=2.5
        )
        self.wait(1.5)
        self.play(
            Create(open_circle),
            Create(filled_dot),
            Write(phi_label),
            Write(zero_label),
            Write(one_label),
            run_time=2
        )
        self.wait(2)
        
        # New threshold values to animate through
        new_thresholds = [0, -1, 3, 2]  # End back at original
        
        for new_phi in new_thresholds:
            # Create new step function pieces
            new_step_left = axes.plot(
                lambda x: 0.05,
                x_range=[-3, new_phi],
                color=RED,
                stroke_width=6
            )
            
            new_step_right = axes.plot(
                lambda x: 1.5,
                x_range=[new_phi, 5],
                color=RED,
                stroke_width=6
            )
            
            # New threshold line
            new_threshold_line = DashedLine(
                axes.c2p(new_phi, 0),
                axes.c2p(new_phi, 1.5),
                color=RED
            )
            
            # New points at discontinuity
            new_open_circle = Circle(radius=0.08, color=RED).move_to(axes.c2p(new_phi, 0.05))
            new_filled_dot = Dot(axes.c2p(new_phi, 1.5), color=RED, radius=0.08)
            
            # New phi label
            new_phi_label = MathTex(f"\\varphi = {new_phi}", color=RED, font_size=28).next_to(axes.c2p(new_phi, 0), DOWN)
            
            # Animate the transition
            self.play(
                Transform(step_left, new_step_left),
                Transform(step_right, new_step_right),
                Transform(threshold_line, new_threshold_line),
                Transform(open_circle, new_open_circle),
                Transform(filled_dot, new_filled_dot),
                Transform(phi_label, new_phi_label),
                run_time=1.5
            )
            self.wait(1)
        
        # Return to original color
        original_step_left = axes.plot(
            lambda x: 0.05,
            x_range=[-3, phi],
            color=ORANGE,
            stroke_width=6
        )
        
        original_step_right = axes.plot(
            lambda x: 1.5,
            x_range=[phi, 5],
            color=ORANGE,
            stroke_width=6
        )
        
        original_threshold_line = DashedLine(
            axes.c2p(phi, 0),
            axes.c2p(phi, 1.5),
            color=ORANGE
        )
        
        original_open_circle = Circle(radius=0.08, color=ORANGE).move_to(axes.c2p(phi, 0.05))
        original_filled_dot = Dot(axes.c2p(phi, 1.5), color=ORANGE, radius=0.08)
        original_phi_label = MathTex("\\varphi", color=ORANGE).next_to(axes.c2p(phi, 0), DOWN)
        
        self.play(
            Transform(step_left, original_step_left),
            Transform(step_right, original_step_right),
            Transform(threshold_line, original_threshold_line),
            Transform(open_circle, original_open_circle),
            Transform(filled_dot, original_filled_dot),
            Transform(phi_label, original_phi_label),
            run_time=1.5
        )
        self.wait(2)
        
        # Fade out all elements
        all_elements = VGroup(
            title, axes, x_label, y_label, step_left, step_right,
            threshold_line, open_circle, filled_dot, phi_label,
            zero_label, one_label, func_def
        )
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 3: Learning Example - Setup
class Scene3_LearningSetup(Scene):
    def construct(self):
        title = Text("Perceptron Learning", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Initial values
        init_text = VGroup(
            MathTex("\\text{Initial Values:}", font_size=36, color=YELLOW),
            MathTex("\\vec{x} = \\begin{bmatrix} 0.7 \\\\ 0.3 \\end{bmatrix}, \\; \\vec{w} = \\begin{bmatrix} 0.4 & 0.1 \\end{bmatrix}, \\; b = 0.5", font_size=32),
            MathTex("\\text{Target} = 0, \\; \\alpha = 0.2, \\; \\varphi = 0", font_size=32)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 0.5)
        
        self.play(Write(init_text), run_time=3)
        
        # Fade out all elements
        all_elements = VGroup(title, init_text)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 4: Learning Example - Forward Pass
class Scene4_ForwardPass(Scene):
    def construct(self):
        title = Text("Forward Pass", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Show calculation
        step1 = MathTex("z = w_1 x_1 + w_2 x_2 + b", font_size=36)
        step2 = MathTex("z = 0.4(0.7) + 0.1(0.3) + 0.5", font_size=36)
        step3 = MathTex("z = 0.28 + 0.03 + 0.5", font_size=36)
        step4 = MathTex("z = 0.81", font_size=40, color=YELLOW)
        
        steps = VGroup(step1, step2, step3, step4).arrange(DOWN, buff=0.5).shift(UP * 0.5)
        
        self.play(Write(step1), run_time=1.5)
        self.wait(1)
        self.play(Write(step2), run_time=1.5)
        self.wait(1)
        self.play(Write(step3), run_time=1.5)
        self.wait(1)
        self.play(Write(step4), run_time=2)
        self.wait(1.5)
        
        # Activation
        activation = MathTex("f(0.81) = 1", font_size=40, color=GREEN).shift(DOWN * 1.5)
        explanation = MathTex("(\\text{since } 0.81 > \\varphi)", font_size=40, color=GREEN).next_to(activation, DOWN)
        
        self.play(Write(activation), run_time=2)
        self.wait(1)
        self.play(Write(explanation), run_time=1.5)
        
        # Fade out all elements
        all_elements = VGroup(title, steps, activation, explanation)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 5: Learning Example - Error Calculation
class Scene5_ErrorCalculation(Scene):
    def construct(self):
        title = Text("Error Calculation", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Show error calculation
        error_formula = MathTex("\\text{Error} = \\text{Target} - \\text{Output}", font_size=36)
        error_result = MathTex("\\text{Error} = 0 - 1 = -1", font_size=48, color=RED)
        
        errors = VGroup(error_formula, error_result).arrange(DOWN, buff=0.6)
        
        self.play(Write(error_formula), run_time=2)
        self.wait(1.5)
        self.play(Write(error_result), run_time=2)
        
        # Fade out all elements
        all_elements = VGroup(title, errors)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 6: Learning Example - Weight Updates
class Scene6_WeightUpdates(Scene):
    def construct(self):
        title = Text("Weight Updates", font_size=42, color=BLUE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Update rule section
        rule = MathTex("\\Delta w_i = \\alpha \\cdot \\text{error} \\cdot x_i", font_size=30, color=YELLOW)
        rule_box = SurroundingRectangle(rule, color=YELLOW, buff=0.2)
        rule_group = VGroup(rule, rule_box)
        
        # Delta calculations section
        deltas_title = Text("Calculate Deltas:", font_size=28, color=ORANGE)
        deltas_equations = VGroup(
            MathTex("\\Delta w_1 = 0.2 \\times (-1) \\times 0.7 = -0.14", font_size=24),
            MathTex("\\Delta w_2 = 0.2 \\times (-1) \\times 0.3 = -0.06", font_size=24),
            MathTex("\\Delta b = 0.2 \\times (-1) \\times 1 = -0.2", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        
        deltas_section = VGroup(deltas_title, deltas_equations)
        deltas_section.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        
        # New weights section
        updates_title = Text("Apply Updates:", font_size=28, color=ORANGE)
        updates_equations = VGroup(
            MathTex("w_1' = w_1 + \\Delta w_1 = 0.4 - 0.14 = 0.26", font_size=24, color=GREEN),
            MathTex("w_2' = w_2 + \\Delta w_2 = 0.1 - 0.06 = 0.04", font_size=24, color=GREEN),
            MathTex("b' = w_3 + \\Delta w_3 = 0.5 - 0.2 = 0.3", font_size=24, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        
        updates_section = VGroup(updates_title, updates_equations)
        updates_section.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        
        # Arrange all sections vertically with moderate spacing
        main_content = VGroup(rule_group, deltas_section, updates_section)
        main_content.arrange(DOWN, buff=0.4)
        main_content.shift(UP * 0.2)  # Position below title with safe margin
        
        # Animations with better pacing
        self.play(Write(rule_group), run_time=2)
        self.wait(2)
        
        self.play(Write(deltas_title), run_time=1.5)
        self.wait(1)
        self.play(Write(deltas_equations), run_time=2.5)
        self.wait(2)
        
        self.play(Write(updates_title), run_time=1.5)
        self.wait(1)
        self.play(Write(updates_equations), run_time=2.5)
        
        # Fade out all elements
        all_elements = VGroup(title, main_content)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 7: Neural Network Structure
class Scene7_NeuralNetwork(Scene):
    def construct(self):
        title = Text("Neural Network", font_size=48, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(2)
        
        # Layer positions
        input_x = -5
        hidden1_x = -2
        hidden2_x = 1
        output_x = 4
        
        # Create layers with explicit node creation
        input_layer = VGroup()
        for y in [1.5, 0.5, -0.5, -1.5]:
            node = Circle(radius=0.25, color=GREEN, fill_opacity=0.5)
            node.shift(input_x * RIGHT + y * UP)
            input_layer.add(node)
        
        hidden1_layer = VGroup()
        for y in [2, 0.5, -1, -2.5]:
            node = Circle(radius=0.25, color=BLUE, fill_opacity=0.5)
            node.shift(hidden1_x * RIGHT + y * UP)
            hidden1_layer.add(node)
        
        hidden2_layer = VGroup()
        for y in [2, 0.5, -1, -2.5]:
            node = Circle(radius=0.25, color=BLUE, fill_opacity=0.5)
            node.shift(hidden2_x * RIGHT + y * UP)
            hidden2_layer.add(node)
        
        output_layer = VGroup()
        output_node = Circle(radius=0.3, color=ORANGE, fill_opacity=0.5)
        output_node.shift(output_x * RIGHT + 0 * UP)
        output_layer.add(output_node)
        
        # Labels
        input_label = Text("Input", font_size=24).next_to(input_layer, DOWN, buff=0.5)
        hidden1_label = Text("Hidden 1", font_size=24).next_to(hidden1_layer, DOWN, buff=0.5)
        hidden2_label = Text("Hidden 2", font_size=24).next_to(hidden2_layer, DOWN, buff=0.5)
        output_label = Text("Output", font_size=24).next_to(output_layer, DOWN, buff=0.5)
        
        # Weight labels
        w1_label = MathTex("w_{n_1}", font_size=28, color=YELLOW).shift(
            (input_x + hidden1_x) / 2 * RIGHT + 2.5 * UP
        )
        w2_label = MathTex("w_{n_2}", font_size=28, color=YELLOW).shift(
            (hidden1_x + hidden2_x) / 2 * RIGHT + 2.5 * UP
        )
        w3_label = MathTex("w_{n_3}", font_size=28, color=YELLOW).shift(
            (hidden2_x + output_x) / 2 * RIGHT + 2.5 * UP
        )
        
        # Create separate connection groups for sequential animation
        input_to_hidden1_connections = VGroup()
        hidden1_to_hidden2_connections = VGroup()
        hidden2_to_output_connections = VGroup()
        
        # Input to Hidden1 connections
        for inp in input_layer:
            for h1 in hidden1_layer:
                input_to_hidden1_connections.add(Line(inp.get_right(), h1.get_left(), color=YELLOW, stroke_width=1))
        
        # Hidden1 to Hidden2 connections
        for h1 in hidden1_layer:
            for h2 in hidden2_layer:
                hidden1_to_hidden2_connections.add(Line(h1.get_right(), h2.get_left(), color=YELLOW, stroke_width=1))
        
        # Hidden2 to Output connections
        for h2 in hidden2_layer:
            for out in output_layer:
                hidden2_to_output_connections.add(Line(h2.get_right(), out.get_left(), color=YELLOW, stroke_width=1))
        
        # Sequential animations as requested
        # 1. Input layer first
        self.play(Create(input_layer), Write(input_label), run_time=2)
        self.wait(1.5)
        
        # 2. Hidden layer 1
        self.play(Create(hidden1_layer), Write(hidden1_label), run_time=2)
        self.wait(1.5)
        
        # 3. Hidden layer 2
        self.play(Create(hidden2_layer), Write(hidden2_label), run_time=2)
        self.wait(1.5)
        
        # 4. Weights between input and hidden1
        self.play(Create(input_to_hidden1_connections), Write(w1_label), run_time=1.5)
        self.wait(1)
        
        # 5. Weights between hidden1 and hidden2
        self.play(Create(hidden1_to_hidden2_connections), Write(w2_label), run_time=1.5)
        self.wait(1)
        
        # 6. Finally output with weights from hidden2
        self.play(
            Create(output_layer), 
            Write(output_label),
            Create(hidden2_to_output_connections), 
            Write(w3_label), 
            run_time=2
        )
        
        # Fade out all elements
        all_elements = VGroup(
            title, input_layer, hidden1_layer, hidden2_layer, output_layer,
            input_label, hidden1_label, hidden2_label, output_label,
            w1_label, w2_label, w3_label, input_to_hidden1_connections,
            hidden1_to_hidden2_connections, hidden2_to_output_connections
        )
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 8: Neural Network Learning Process
class Scene8_NeuralNetworkLearning(Scene):
    def construct(self):
        title = Text("Neural Network Learning", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Learning process steps
        main_title = Text("Learning Process", font_size=32, color=RED)
        
        step1 = VGroup(
            Text("1. Forward Pass", font_size=28, color=GREEN),
            Text("Calculate outputs layer by layer", font_size=22, color=GRAY)
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        
        step2 = VGroup(
            Text("2. Compute Error", font_size=28, color=YELLOW),
            Text("Use cost function (e.g., MSE)", font_size=22, color=GRAY)
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        
        step3 = VGroup(
            Text("3. Backpropagation", font_size=28, color=ORANGE),
            Text("Update weights from output to input", font_size=22, color=GRAY)
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        
        # Combine all steps into one group with proper spacing
        learning_steps = VGroup(step1, step2, step3)
        learning_steps.arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        
        # Arrange main content
        main_content = VGroup(main_title, learning_steps)
        main_content.arrange(DOWN, buff=0.4)
        main_content.shift(UP * 0.5)
        
        # Update formula
        formula = MathTex("w_i' = w_i - \\alpha \\nabla C(w)", font_size=36, color=BLUE)
        formula.shift(DOWN * 2.5)
        formula_box = SurroundingRectangle(formula, color=BLUE, buff=0.2)
        
        # Animations - display each step individually
        self.play(Write(main_title), run_time=2)
        self.wait(1)
        
        # Step 1: Forward Pass
        self.play(Write(step1), run_time=2)
        self.wait(5)
        
        # Step 2: Compute Error
        self.play(Write(step2), run_time=2)
        self.wait(5)
        
        # Step 3: Backpropagation
        self.play(Write(step3), run_time=2)
        self.wait(3)
        
        # Formula
        self.play(Write(formula), Create(formula_box), run_time=2.5)
        self.wait(3)
        
        # Fade out all elements
        all_elements = VGroup(title, main_content, formula, formula_box)
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)


# Scene 9: Complete Overview
class Scene9_CompleteOverview(Scene):
    def construct(self):
        title = Text("From Perceptron to Neural Network", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Single perceptron
        perceptron_title = Text("Single Perceptron", font_size=28, color=GREEN).shift(LEFT * 4 + UP * 2)
        perceptron_desc = VGroup(
            Text("• Linear classifier", font_size=24),
            Text("• Limited complexity", font_size=24),
            Text("• Step function", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(perceptron_title, DOWN, buff=0.3)
        
        # Neural network
        nn_title = Text("Neural Network", font_size=28, color=ORANGE).shift(RIGHT * 4 + UP * 2)
        nn_desc = VGroup(
            Text("• Multiple layers", font_size=24),
            Text("• High complexity", font_size=24),
            Text("• Non-linear activation", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(nn_title, DOWN, buff=0.3)
        
        # Arrow
        arrow = Arrow(LEFT * 1.5 + UP * 1, RIGHT * 1.5 + UP * 1, color=YELLOW, buff=0.5)
        arrow_label = Text("Stacking", font_size=24, color=YELLOW).next_to(arrow, UP)
        
        # Key concepts
        key_title = Text("Key Concepts", font_size=28, color=RED).shift(DOWN * 0.5)
        key_concepts = VGroup(
            Text("• Iterative learning through error correction", font_size=24),
            Text("• Backpropagation for multi-layer updates", font_size=24),
            Text("• Gradient descent for weight updates", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(key_title, DOWN, buff=0.3)
        
        # Animations
        self.play(Write(perceptron_title), run_time=2)
        self.wait(1)
        self.play(Write(perceptron_desc), run_time=2.5)
        self.wait(2)
        
        self.play(Create(arrow), Write(arrow_label), run_time=2)
        self.wait(2)
        
        self.play(Write(nn_title), run_time=2)
        self.wait(1)
        self.play(Write(nn_desc), run_time=2.5)
        self.wait(2)
        
        self.play(Write(key_title), run_time=2)
        self.wait(1)
        self.play(Write(key_concepts), run_time=3)
        
        # Fade out all elements
        all_elements = VGroup(
            title, perceptron_title, perceptron_desc, nn_title, nn_desc,
            arrow, arrow_label, key_title, key_concepts
        )
        self.wait(5)
        self.play(FadeOut(all_elements), run_time=2)